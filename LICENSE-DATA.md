# License — code vs data

This repo ships under **Apache-2.0** (see `LICENSE`). Skill code, schemas, scripts, and shared utilities are all Apache-2.0.

**Bundled reference data files are licensed per-file**, not under Apache-2.0. Each data file declares its own license in either an inline header comment OR a co-located `ATTRIBUTION.md` (preferably both). The currently bundled data and its licenses are listed below.

**Production-scale reference data is NOT bundled.** Skills that benefit from large external lexicons / corpora / dictionaries (`linguistic-lexicon`, `linguistic-annotate`, etc.) load from a user-provided path via env var. See "Bring your own data" below.

## Why the split

Apache-2.0 governs code that we write and distribute. It does not grant us permission to bundle third-party data assets under terms that conflict with those assets' upstream licenses. Reference dictionaries like words.hk carry CC-BY-NC-4.0; corpus snapshots carry their own postures. Bundling them — even partially — would either violate their licenses or require us to impose sub-license restrictions incompatible with Apache-2.0's permissive intent.

The split also keeps the repo useful to the broadest set of contributors. A researcher at a university, a startup engineer, and an open-source hobbyist can each clone this repo and build skills against their own licensed copy of the reference data, without any of them being blocked by data that only one party can legally distribute.

The precedent is the Hugging Face `datasets` library: the library code is Apache-2.0; each dataset card declares its own license; users opt into both independently. This repo follows the same model — the skill code is the library, and each reference corpus is a dataset with its own terms.

## The schema/code/data layer table

| Layer | Where in this repo | License |
|---|---|---|
| Skill code (Python, regex, schema, validators) | `skills/**/*.py` + `skills/_linguistic_shared/*.py` | Apache-2.0 |
| Data schema (JSONL field definitions, etc.) | Documented inline in `SKILL.md` for each consuming skill | Apache-2.0 |
| Tiny example data (≤20 entries, fully synthetic or CC0) | `skills/<name>/samples/*.jsonl` | CC0 (declared in `samples/README.md`) |
| Production data (e.g. words.hk-derived `glossary_v9.jsonl`, full SIL Glottolog snapshots, etc.) | **Not committed.** User provides via `LEXICON_PATH` / `JYUTPING_GLOSSARY_PATH` / similar env var. | Whatever upstream dictates (CC-BY-NC for words.hk, CC-BY for SIL, etc.) |
| Path-resolution helper | `skills/_linguistic_shared/lexicon_loader.py` (added in VOT-2107) | Apache-2.0 |
| Already-bundled reference data (small, permissive only) | `skills/_linguistic_shared/data/iso_639_3_snapshot.tsv` (174 KB SIL — see existing `ATTRIBUTION.md` shipped via VOT-2102) | Per-file `ATTRIBUTION.md` |

## Currently bundled data (small, permissive only)

| File | Source | License | Documented at |
|---|---|---|---|
| `skills/_linguistic_shared/data/iso_639_3_snapshot.tsv` | SIL International ISO 639-3 code tables | SIL Language Technology Terms (permissive with attribution) | `skills/_linguistic_shared/data/ATTRIBUTION.md` |
| `skills/linguistic-lexicon/samples/sample.jsonl` | 20 hand-authored synthetic Cantonese MWEs for tutorials + tests | CC0 (declared in `skills/linguistic-lexicon/samples/sample.LICENSE`) | `skills/linguistic-lexicon/samples/README.md` |

## Bring your own data (the BYO pattern)

For production-scale reference data (full words.hk glossary, full Glottolog dump, large parallel corpora, etc.), set an env var pointing to your local copy. Skills consult the env var via `skills/_linguistic_shared/lexicon_loader.py` and fall back to the tiny CC0 sample if no env var is set (degraded but functional).

### Supported env vars

- `LEXICON_PATH` — generic lexicon path, used by the `linguistic-lexicon` skill
- `JYUTPING_GLOSSARY_PATH` — Jyutping glossary path, used by the `linguistic-annotate` skill (Cantonese pronunciation annotation)
- (more env vars MAY be added by future skills; the pattern stays the same)

### Example: using the words.hk glossary

```bash
# words.hk's glossary_v9.jsonl is CC-BY-NC-4.0; not committed to this repo.
# Download separately per words.hk's terms, then point the env var:
export JYUTPING_GLOSSARY_PATH=/path/to/glossary_v9.jsonl
```

Skills will use the full 55 K-entry glossary instead of the 20-entry CC0 sample.

### Adding a new bundled data file

If you bundle a NEW reference data file into this repo:

1. Confirm the source license permits redistribution compatible with this repo's Apache-2.0 code (CC0, CC-BY, SIL Language Technology Terms, and Public Domain are all acceptable; CC-BY-NC and proprietary licenses are not).
2. Add the file with an inline header comment block (`# source:`, `# snapshot_date:`, `# license:` lines for text formats; a sidecar `.LICENSE` file for binary formats).
3. Add or update a `samples/README.md` or `data/ATTRIBUTION.md` co-located with the file.
4. Update the "Currently bundled data" table in this file.
5. For data WITHOUT a permissive license (CC-BY-NC, copyleft, proprietary), **do not bundle**. Use the BYO env var pattern instead.

## CI enforcement

The license-check workflow at `.github/workflows/license-check.yml` (added in VOT-2104) audits Python dependency licenses. It does **not** currently audit bundled data file licenses — that is a maintainer responsibility tracked here. Future work may add an automated `data-license-check.yml` workflow if the bundled data surface grows.

## See also

- `THIRD_PARTY_LICENSES.md` — Python dependency licenses (VOT-2104)
- `PRIVACY.md` — telemetry / phone-home posture (VOT-2115)
- `LICENSE` — Apache-2.0 license text
- `NOTICE` — copyright + Apache-2.0 attribution (VOT-2106, pending)
