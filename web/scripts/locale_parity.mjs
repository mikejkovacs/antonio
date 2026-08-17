// Run the RUNTIME locale matcher (lib/locale.ts — the one that actually serves) over
// ../scripts/locale_fixtures.json and print the results as JSON on stdout.
//
// scripts/check_locale_parity.py runs this, runs the Python mirror over the same
// fixtures, and fails if the two disagree. The matcher is the only component whose
// behaviour must be identical in the harness and in production: if they diverge, the
// golden gate grades a slice selection nobody ships.
//
// lib/locale.ts is TypeScript, so it is compiled to a scratch directory first with the
// repo's own tsc. Run from web/:  node scripts/locale_parity.mjs
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const web = join(here, "..");
const fixturesPath = join(web, "..", "scripts", "locale_fixtures.json");

const out = mkdtempSync(join(tmpdir(), "locale-parity-"));
try {
  execFileSync(
    join(web, "node_modules", ".bin", "tsc"),
    ["lib/locale.ts", "--outDir", out, "--module", "esnext", "--target", "es2022",
     "--moduleResolution", "bundler", "--skipLibCheck", "--ignoreConfig", "--types", "node"],
    { cwd: web, stdio: ["ignore", "inherit", "inherit"] },
  );

  const { detectAreas, areasInText, detectLocale } = await import(
    pathToFileURL(join(out, "locale.js")).href
  );
  const fixtures = JSON.parse(readFileSync(fixturesPath, "utf8"));

  console.log(JSON.stringify({
    text_cases: fixtures.text_cases.map((c) => areasInText(c.text)),
    conversation_cases: fixtures.conversation_cases.map((c) => detectAreas(c.turns)),
    // The signal is per-request content the harness must reproduce exactly: it rides in
    // the message stream, so a divergence would grade a turn production never sends.
    locale_cases: fixtures.locale_cases.map((c) => detectLocale(c.turns)),
  }));
} finally {
  rmSync(out, { recursive: true, force: true });
}
