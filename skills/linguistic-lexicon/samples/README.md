# linguistic-lexicon — bundled sample

Tiny CC0 sample lexicon (20 entries) for tutorials, unit tests, and demo runs
when no production lexicon is available via the `LEXICON_PATH` env var.

**Not** a usable production lexicon. For real work, point `LEXICON_PATH` or
`JYUTPING_GLOSSARY_PATH` at your own data file. See `../../../LICENSE-DATA.md`
for the bring-your-own-data pattern.

## License

This sample is **CC0 / public domain** — see `sample.LICENSE`. Hand-authored
synthetic entries covering common Cantonese MWEs and idiomatic expressions; not
derived from any specific lexicon source.

## Schema

Each line of `sample.jsonl` is a JSON object with these fields:

| Field        | Type             | Description                                                                 |
|--------------|------------------|-----------------------------------------------------------------------------|
| `word_trad`  | string           | Headword in Traditional Chinese characters                                  |
| `word_simp`  | string           | Headword in Simplified Chinese characters                                   |
| `jyutping`   | array of strings | Jyutping romanisation (one string per pronunciation variant)                |
| `pos`        | string           | Part of speech in Chinese (e.g. `形容詞`, `動詞`, `諺語`, `副詞`)           |
| `frequency`  | number           | Synthetic frequency score (arbitrary scale; for demo/test ordering only)    |
| `meanings`   | object           | Sense container; currently one key: `english` (string gloss)               |

Example entry:

```json
{"word_trad": "飲茶", "word_simp": "饮茶", "jyutping": ["jam2 caa4"], "pos": "動詞 / 名詞", "frequency": 5.10, "meanings": {"english": "yum cha; to have dim sum with tea; a Cantonese meal tradition"}}
```

## Coverage

The 20 entries cover a mix of registers:
- **Formal / literary**: proverbs (`諺語`) with moral content
- **Colloquial**: everyday expressions marked `(colloquial)` in the English gloss
- **Cultural**: terms tied to Cantonese social practices (yum cha, binge-watching dramas)
- **Idiomatic MWEs**: multi-word expressions that resist literal translation — the
  primary use case for MWE-aware RAG glossary injection and MT post-edit

All entries are hand-authored synthetic content — suitable for exercising tooling
but not representative of corpus frequency or exhaustive sense coverage.
