// gaps_by_area.mjs — the standing post-launch gap detector.
//
// TWO SIGNALS, from the same Neon `turns` table, both of which are otherwise invisible:
//
//   DEMAND   a family named an Ontario municipality we have NOT onboarded. The turn looks
//            perfectly fine in the log — the model answers federal/provincial, nothing
//            errors — and the only trace that a Sudbury family came and got a thinner
//            answer than a Hamilton family is the place name in their own words. Matched
//            against the projected province-wide name table
//            (scripts/fixtures/projected_ontario_crosswalk.csv), which knows all 444
//            municipalities and which service area each belongs to. This is the wave
//            ordering's reality check: if demand disagrees with population, say so.
//
//   DROPPED NAME  a family wrote one of the 187 place names session S1 pruned from the
//            crosswalk (Bramalea, Keswick, Malton, Aldershot, King City …). Those names no
//            longer route anywhere — by owner decision 4, Job 1 carries municipality and
//            FORMER-MUNICIPALITY names only, and a subdivision or planned community was
//            never a municipality. This section is the RELIEF VALVE'S ONLY EVIDENCE BASE:
//            the plan re-admits a dropped name on measured frequency and never on argument
//            (notes/former_municipality_prune.md; notes/ontario_expansion_plan.md S1 step 2),
//            and without this the drop would be invisible — the turn looks fine, the model
//            asks which city, and nothing anywhere records that the family already said.
//
//   LOCAL GAP  a slice WAS attached (turns.areas is set) and the assistant still reached
//            for gap language — "I don't have", "not in what I can see", "you'd need to
//            check with". Advisory by construction: the phrase list is a heuristic, and a
//            legitimate scope decline (clinical, legal, non-Ontario, 65+) can trip it. Read
//            the turns, don't count them. What it is good for is ranking WHICH covered area
//            to send a retro pass at.
//
// Usage (DATABASE_URL from web/.env.local):
//   npm run gaps:areas
//   npm run gaps:areas -- --since 2026-08-01 --limit 20
//   npm run gaps:areas -- --show-turns          # print the matching turns, not just counts
import { neon } from "@neondatabase/serverless";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const HERE = dirname(fileURLToPath(import.meta.url));
const FIXTURE = resolve(HERE, "../../scripts/fixtures/projected_ontario_crosswalk.csv");
const PRUNED = resolve(HERE, "../../scripts/fixtures/pruned_former_names.csv");
const MATCHER = resolve(HERE, "../prompt/locale_matcher.json");

const url = process.env.DATABASE_URL;
if (!url || url.includes("placeholder")) {
  console.error("DATABASE_URL is not set to a real Neon string in web/.env.local.");
  process.exit(1);
}
const sql = neon(url);

const args = process.argv.slice(2);
const flag = (n, d) => {
  const i = args.indexOf(`--${n}`);
  return i >= 0 && args[i + 1] && !args[i + 1].startsWith("--") ? args[i + 1] : d;
};
const since = flag("since", "1970-01-01");
const limit = Number(flag("limit", "30"));
const showTurns = args.includes("--show-turns");

// The six areas Layer 1 covers. Everything else in the fixture is demand for coverage we
// do not have yet.
const COVERED = new Set(["hamilton", "toronto", "peel", "halton", "york", "simcoe"]);

// Gap language. Deliberately narrow: these are phrases about the KNOWLEDGE BASE being
// thin, not the six scope declines, which are a different thing and legitimate.
const GAP_PHRASES = [
  "i don't have", "i do not have", "not in what i can see", "isn't in what i can see",
  "i can't see any", "i don't see any", "nothing specific", "no specific local",
  "you'd need to check with", "you would need to check with", "you'll want to contact",
  "i'm not able to confirm", "not something i have", "i don't have details",
];

// ── the projected name table → token → {slug, municipality} ──────────────────
// Same normalisation as web/lib/locale.ts and scripts/build_locale_matcher.py: lowercase,
// drop apostrophes, hyphens and slashes to spaces, collapse whitespace. A token is used
// only if it is unambiguous across the province and at least 5 characters — the same
// asymmetry the matcher itself applies, because a false attach here would mis-attribute
// demand to the wrong area.
const norm = (s) =>
  s.replace(/['’]/g, "").replace(/[‐-―\-/]+/g, " ").replace(/\s+/g, " ").trim().toLowerCase();

function parseCsv(text) {
  const rows = [];
  let row = [], field = "", q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"' && text[i + 1] === '"') { field += '"'; i++; }
      else if (c === '"') q = false;
      else field += c;
    } else if (c === '"') q = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n") { row.push(field); rows.push(row); row = []; field = ""; }
    else if (c !== "\r") field += c;
  }
  if (field || row.length) { row.push(field); rows.push(row); }
  return rows;
}

function buildTokens() {
  const rows = parseCsv(readFileSync(FIXTURE, "utf-8"));
  const head = rows.shift();
  const col = Object.fromEntries(head.map((h, i) => [h, i]));
  const claims = new Map();   // token -> Set(slug)
  const label = new Map();    // token -> "Municipality (Area)"
  const areaName = new Map(); // slug -> short name
  const areaPop = new Map();

  const claim = (tok, slug, text) => {
    const k = norm(tok);
    if (k.length < 5) return;
    if (!claims.has(k)) claims.set(k, new Set());
    claims.get(k).add(slug);
    if (!label.has(k)) label.set(k, text);
  };

  for (const r of rows) {
    if (!r[col.municipality]) continue;
    const slug = r[col.area_slug], short = r[col.area_short];
    areaName.set(slug, short);
    areaPop.set(slug, (areaPop.get(slug) || 0) + Number(r[col.population_2021] || 0));
    if (r[col.municipal_status] === "Upper Tier") continue;
    claim(r[col.municipality], slug, `${r[col.municipality]} (${short})`);
    claim(short, slug, `${short} (area name)`);
    for (const a of (r[col.former_municipalities] || "").split("|").filter(Boolean)) {
      claim(a, slug, `${a} — former name of ${r[col.municipality]} (${short})`);
    }
  }
  const tokens = [];
  for (const [k, slugs] of claims) {
    if (slugs.size !== 1) continue;         // ambiguous province-wide: drop, same as the matcher
    tokens.push({ token: k, slug: [...slugs][0], label: label.get(k) });
  }
  tokens.sort((a, b) => b.token.length - a.token.length);  // longest first
  return { tokens, areaName, areaPop };
}

const { tokens, areaName, areaPop } = buildTokens();

// The names S1 pruned, written by the prune itself so this list cannot drift from the data.
// Matched longest-first like everything else; a dropped name is reported under the area it
// USED to reach, which is the number the re-admission decision needs.
const droppedNames = (() => {
  const rows = parseCsv(readFileSync(PRUNED, "utf-8"));
  const head = rows.shift();
  const col = Object.fromEntries(head.map((h, i) => [h, i]));
  // A name the relief valve has since put back is no longer dropped — reporting it as demand
  // for a name we already serve would make the valve look like it had never been pulled. Read
  // from the live matcher rather than from a second list, so this self-corrects on every
  // re-admission without anyone remembering to edit the fixture.
  const live = new Set(Object.keys(JSON.parse(readFileSync(MATCHER, "utf-8")).tokens));
  return rows
    .filter((r) => r[col.dropped_name] && !live.has(norm(r[col.dropped_name])))
    .map((r) => ({
      token: norm(r[col.dropped_name]),
      name: r[col.dropped_name],
      municipality: r[col.municipality],
      slug: r[col.area_slug],
    }))
    .sort((a, b) => b.token.length - a.token.length);
})();

function droppedNamed(text) {
  const hay = ` ${norm(text)} `;
  return droppedNames.filter((d) => hay.includes(` ${d.token} `));
}

function areasNamed(text) {
  // LONGEST TOKEN FIRST, and a matched span is CONSUMED — the same rule web/lib/locale.ts
  // applies, and the reason it matters here is live: "Mount Forest Ontario" must attribute
  // demand to Wellington and must not also fire bare "Forest" (a former name of Lambton
  // Shores) and invent a second area's worth of demand out of one family.
  let hay = ` ${norm(text)} `;
  const hits = new Map();
  for (const t of tokens) {
    const pad = ` ${t.token} `;
    let i = hay.indexOf(pad);
    if (i < 0) continue;
    while (i >= 0) {
      hay = hay.slice(0, i + 1) + " ".repeat(t.token.length) + hay.slice(i + 1 + t.token.length);
      i = hay.indexOf(pad);
    }
    if (!hits.has(t.slug)) hits.set(t.slug, t.label);
  }
  return hits;
}

// ── pull the turns ───────────────────────────────────────────────────────────
const turns = await sql`
  select thread_id, turn_index, created_at, user_text, assistant_text, areas
  from turns
  where created_at >= ${since}
  order by created_at
`;

const demand = new Map();   // slug -> {turns, threads:Set, examples:[]}
const gaps = new Map();     // slug -> {turns, threads:Set, examples:[]}
const dropped = new Map();  // dropped name -> {turns, threads:Set, examples:[], ...}

for (const t of turns) {
  const named = areasNamed(t.user_text || "");
  for (const [slug, label] of named) {
    if (COVERED.has(slug)) continue;
    if (!demand.has(slug)) demand.set(slug, { turns: 0, threads: new Set(), examples: [] });
    const d = demand.get(slug);
    d.turns++; d.threads.add(t.thread_id);
    if (d.examples.length < 3) d.examples.push({ label, at: t.created_at, q: t.user_text });
  }

  for (const d of droppedNamed(t.user_text || "")) {
    if (!dropped.has(d.name)) {
      dropped.set(d.name, { ...d, turns: 0, threads: new Set(), examples: [] });
    }
    const rec = dropped.get(d.name);
    rec.turns++; rec.threads.add(t.thread_id);
    if (rec.examples.length < 3) rec.examples.push({ at: t.created_at, q: t.user_text });
  }

  const attached = (t.areas || "").split(",").map((s) => s.trim()).filter(Boolean);
  if (!attached.length) continue;
  const a = (t.assistant_text || "").toLowerCase();
  const phrase = GAP_PHRASES.find((p) => a.includes(p));
  if (!phrase) continue;
  for (const slug of attached) {
    if (!gaps.has(slug)) gaps.set(slug, { turns: 0, threads: new Set(), examples: [] });
    const g = gaps.get(slug);
    g.turns++; g.threads.add(t.thread_id);
    if (g.examples.length < 3) g.examples.push({ phrase, at: t.created_at, q: t.user_text });
  }
}

const fmt = (ts) => new Date(ts).toISOString().slice(0, 10);
const pad = (s, n) => String(s).padEnd(n);

console.log(`\n${turns.length} turn(s) since ${since}\n`);

console.log("DEMAND — turns naming an Ontario area we have NOT onboarded");
console.log("(rank against the manifest's population order; a mismatch is a reason to re-partition)\n");
const dr = [...demand.entries()].sort((a, b) => b[1].threads.size - a[1].threads.size).slice(0, limit);
if (!dr.length) console.log("  none\n");
for (const [slug, d] of dr) {
  console.log(`  ${pad(slug, 20)} ${pad(d.threads.size + " thread(s)", 14)} ${d.turns} turn(s)   ` +
              `pop ${(areaPop.get(slug) || 0).toLocaleString()}`);
  if (showTurns) for (const e of d.examples) {
    console.log(`      ${fmt(e.at)}  matched ${e.label}`);
    console.log(`         "${(e.q || "").replace(/\s+/g, " ").slice(0, 120)}"`);
  }
}

console.log("\nDROPPED NAMES — a family wrote a place name S1 pruned, so nothing routed");
console.log("(the relief valve's evidence: re-admit on measured frequency, never on argument)\n");
const pr = [...dropped.values()].sort((a, b) => b.threads.size - a.threads.size).slice(0, limit);
if (!pr.length) console.log("  none\n");
for (const d of pr) {
  console.log(`  ${pad(d.name, 24)} ${pad(d.threads.size + " thread(s)", 14)} ${d.turns} turn(s)   ` +
              `would have reached ${d.municipality} (${areaName.get(d.slug) || d.slug})`);
  if (showTurns) for (const e of d.examples) {
    console.log(`      ${fmt(e.at)}  "${(e.q || "").replace(/\s+/g, " ").slice(0, 120)}"`);
  }
}

console.log("\nLOCAL GAP (ADVISORY) — a slice was attached and the answer still reached for gap language");
console.log("(a heuristic phrase match; read the turns before believing a count)\n");
const gr = [...gaps.entries()].sort((a, b) => b[1].turns - a[1].turns).slice(0, limit);
if (!gr.length) console.log("  none\n");
for (const [slug, g] of gr) {
  console.log(`  ${pad(slug, 20)} ${pad(g.threads.size + " thread(s)", 14)} ${g.turns} turn(s)`);
  if (showTurns) for (const e of g.examples) {
    console.log(`      ${fmt(e.at)}  "${e.phrase}"`);
    console.log(`         "${(e.q || "").replace(/\s+/g, " ").slice(0, 120)}"`);
  }
}
console.log("");
