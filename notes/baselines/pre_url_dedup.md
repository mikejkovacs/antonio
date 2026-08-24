# Pre-URL-dedup artifact baseline

Banked 2026-08-24 before the URL de-duplication renderer change.
The BYTES live in git; this is the durable pointer to them, so a later diff needs no archaeology.

**Commit: `eef691872f8d383591e3219d734b5f81e6e8c6d3`**

Recover any artifact with:
```bash
git show eef691872f8d383591e3219d734b5f81e6e8c6d3:alpha_context_core.txt > /tmp/core_pre_dedup.txt
```

| artifact | bytes | sha256 (first 16) |
|---|---:|---|
| `alpha_context_core.txt` | 639295 | `bbf1067a82a3a4ae` |
| `alpha_context_compact.txt` | 1942965 | `2a1db89cbdb6b399` |
| `alpha_context_slice_durham.txt` | 9166 | `2a39dcf29a910f3f` |
| `alpha_context_slice_halton.txt` | 134574 | `293a43522dd0b44f` |
| `alpha_context_slice_hamilton.txt` | 287390 | `2d28c6773e482941` |
| `alpha_context_slice_london.txt` | 9146 | `8028830107489761` |
| `alpha_context_slice_niagara.txt` | 10764 | `d301bfae1cc05535` |
| `alpha_context_slice_ottawa.txt` | 3145 | `a701f1f7034be97a` |
| `alpha_context_slice_peel.txt` | 223683 | `adf5ed3fad21fe93` |
| `alpha_context_slice_simcoe.txt` | 291058 | `c7c4bbe981779d6d` |
| `alpha_context_slice_toronto.txt` | 129988 | `2d16c7bf182a9072` |
| `alpha_context_slice_waterloo.txt` | 7472 | `0a963d8f74c2193c` |
| `alpha_context_slice_york.txt` | 253450 | `718c037f06ae1869` |
