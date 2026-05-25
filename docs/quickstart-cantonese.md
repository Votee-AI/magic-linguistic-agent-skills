# Quickstart: Cantonese (yue)

A reproducible walkthrough for running the linguistic skill suite on Cantonese from a clean clone.

## Language profile

| Field | Value |
|---|---|
| ISO 639-3 | `yue` |
| Glottolog | `cant1236` |
| Language family | Sino-Tibetan → Sinitic |
| Joshi resource class | ~4 (substantial online presence; HuggingFace, Wikipedia, OPUS, CC-100 — not as large as Mandarin but well above class 2) |
| Tonality | Tonal — 6 contour tones + 1 checked tone (9 tones in some counting conventions) |
| Morphology | Analytic (largely isolating); minimal inflectional morphology |
| Word order | SVO with topic-prominent pragmatics |
| Script(s) | Traditional Chinese characters (primary); Jyutping romanization for pronunciation annotation |
| Notes | Distinct from Mandarin (cmn) in phonology, lexicon, and significant grammatical features. Macrolanguage `zho` must be disambiguated to `yue` before any data or model decision. |

## Why Cantonese is non-trivial to model

- Tonal distinction in romanization (Jyutping tone numbers 1–6+): fertility-inflating for subword tokenizers trained on Mandarin
- Written Cantonese (書面語) and colloquial Cantonese (口語) are distinct registers; corpus mixing degrades both
- Most Mandarin-trained tokenizers give poor fertility on Cantonese colloquial text — audit with `linguistic-tokenize` before committing to a vocab

## Recommended env-var setup

words.hk's `glossary_v9.jsonl` (~55 K entries, CC-BY-NC-4.0) is the best freely available Jyutping-annotated lexicon. It is not bundled in this repo (license boundary — see `LICENSE-DATA.md`). Download it per words.hk's terms, then:

```bash
export JYUTPING_GLOSSARY_PATH=/path/to/glossary_v9.jsonl
```

Without this, skills fall back to the bundled 20-entry CC0 sample at `skills/linguistic-lexicon/samples/sample.jsonl`. The sample is sufficient for demos and integration tests but not production use.

## 5-command invocation

```bash
# 1. Clone and enter repo
git clone https://github.com/Votee-AI/magic-linguistic-agent-skills.git
cd magic-linguistic-agent-skills

# 2. Install dependencies
pip install -r requirements.txt

# 3. Point at your Jyutping glossary (optional; falls back to CC0 sample if unset)
export JYUTPING_GLOSSARY_PATH=/path/to/glossary_v9.jsonl

# 4. Link skills into Claude Code
ln -s "$(pwd)/skills" ~/.claude/skills/linguistic

# 5. Open Claude Code and ask:
#    "Help me fine-tune an LLM for Cantonese (yue)"
```

## Expected Phase Indicator output

When the orchestrator activates, the first substantive response includes a Phase Indicator:

```
[Phase: Scope | Language: Cantonese (yue) | Resource Class: 4 | Skills routed: scope, scripts, ethics]
```

The orchestrator confirms `yue` (not the macrolanguage `zho`), assigns resource class 4, and routes to `linguistic-scope` for Glottolog lookup and typology, then `linguistic-scripts` for script/romanization policy, then `linguistic-ethics` for the early FPIC/CARE gate.

## Downstream skill chain (Scope phase)

```
linguistic-orchestrator
  └─ linguistic-scope        — resolves yue / cant1236, Joshi class, typology vector
       └─ linguistic-scripts — Unicode block (CJK Unified Ideographs), Jyutping normalization policy
            └─ linguistic-ethics — FPIC check (Cantonese: active community, not endangered; standard gate)
```

After Scope exits, the Acquire phase typically routes:

```
linguistic-corpus   — OPUS, CC-Cantonese, Common Crawl yue shard
linguistic-bitext   — if MT is the goal; LASER3/SONAR mining
linguistic-tokenize — fertility audit vs. Mandarin-trained baseline
```

## Key decisions the scope phase makes for Cantonese

1. **Script policy:** Traditional Chinese characters + NFC normalization. NFKC is unsafe here — it collapses presentation forms used in legacy Cantonese typesetting.
2. **Register policy:** Decide upfront whether the target is written (書面語) or colloquial (口語). Mixing without stratification is the most common Cantonese corpus mistake.
3. **Transfer source:** Mandarin (cmn) is the closest high-resource Sinitic option. Typologically reasonable but phonologically mismatched — the tokenizer audit (step 3 of Acquire) will quantify the fertility hit.
4. **Eval benchmark:** FLORES-200 includes `yue_Hant`. Use chrF++ as primary metric (not BLEU).

## Per-skill reference docs

- `skills/linguistic-orchestrator/SKILL.md` — pipeline shape and routing logic
- `skills/linguistic-scope/SKILL.md` — language disambiguation, Joshi classification, typology
- `skills/linguistic-scripts/SKILL.md` — Unicode blocks, normalization, romanization
- `skills/linguistic-tokenize/SKILL.md` — fertility audit, vocab extension
- `skills/linguistic-annotate/SKILL.md` — Jyutping annotation projects, IAA for tonal labels

## See also

- `docs/ENV_VARS.md` — full env-var catalog including `JYUTPING_GLOSSARY_PATH`
- `docs/INSTALL.md` — install matrix for Claude Code, Cursor, ADK, raw Python
- `docs/SYSREQS.md` — system requirements and optional deps
- `LICENSE-DATA.md` — why words.hk glossary is BYO
