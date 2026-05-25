# Environment variables

Every env var consumed by the suite, with purpose, default behaviour, and which skill reads it.

## Lexicon / glossary paths

| Var | Default | Read by | Purpose |
|---|---|---|---|
| `LEXICON_PATH` | unset → bundled CC0 sample | `linguistic-lexicon` (primary), `linguistic-annotate` (secondary) | Absolute path to a user-provided lexicon JSONL. When set and file exists: used. When set and file missing: loud `UserWarning` then falls through to next in chain. When unset: bundled CC0 sample. |
| `JYUTPING_GLOSSARY_PATH` | unset → falls through | `linguistic-annotate` (primary for Cantonese), `linguistic-lexicon` (secondary) | Same semantics as `LEXICON_PATH` but scoped to Jyutping-annotated lexicons (e.g. words.hk `glossary_v9.jsonl`). Skill-specific precedence lets `linguistic-annotate` prefer this over the generic `LEXICON_PATH`. |

### Precedence chain

Implemented in `skills/_linguistic_shared/lexicon_loader.py` (VOT-2107):

```
1. LEXICON_PATH          — generic; checked first by default
2. JYUTPING_GLOSSARY_PATH — Jyutping-specific; checked second by default
3. Bundled CC0 sample    — skills/linguistic-lexicon/samples/sample.jsonl (20 entries)
4. None                  — caller decides whether to degrade or raise
```

Skills can override this default by passing a custom `env_vars` iterable to `resolve_lexicon_path()`. For example, `linguistic-annotate` may put `JYUTPING_GLOSSARY_PATH` first when operating on Cantonese data.

When a var is set but the file does not exist, the loader emits a `UserWarning` and continues down the chain rather than silently falling through. This makes misconfigured paths visible in logs.

### Example: BYO words.hk glossary (Cantonese)

words.hk's `glossary_v9.jsonl` is CC-BY-NC-4.0 and is NOT bundled in this repo. Download it per words.hk's terms, then:

```bash
export JYUTPING_GLOSSARY_PATH=/path/to/glossary_v9.jsonl
```

Skills using the helper will pick it up automatically on next invocation.

### Example: BYO generic lexicon

```bash
export LEXICON_PATH=/data/my-corpus/lexicon.jsonl
```

## Telemetry / privacy

None. The suite ships with zero outbound network calls by default. No data is sent to any external endpoint during normal operation. See `PRIVACY.md` (added in VOT-2115).

## OS / shell

Standard `HOME`, `PATH`, and `PYTHONPATH` apply. No magic skill-specific overrides exist today. Future skills that add env vars MUST update this catalog at the same time.

## Adding a new env var (for contributors)

1. Add the var to `skills/_linguistic_shared/lexicon_loader.py` (or create a new helper if unrelated to lexicon loading).
2. Add a row to the table above in this file.
3. Update the relevant skill's `SKILL.md` frontmatter or body to document it.
4. Add a test in `tests/` that exercises both the set-and-valid and set-and-missing paths.

## See also

- `docs/INSTALL.md` — install matrix
- `docs/SYSREQS.md` — system requirements
- `LICENSE-DATA.md` — why production data is bring-your-own (CC-BY-NC vs Apache-2.0 boundary)
- `skills/_linguistic_shared/lexicon_loader.py` — implementation of the env-var precedence chain
