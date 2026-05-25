# Quickstart: Khmer (khm)

A reproducible walkthrough for running the linguistic skill suite on Khmer from a clean clone.

## Language profile

| Field | Value |
|---|---|
| ISO 639-3 | `khm` |
| Glottolog | `khme1253` |
| Language family | Austroasiatic → Mon-Khmer |
| Joshi resource class | ~3 (FLORES-200 included; Wikipedia present; some parallel data via OPUS and ALT; below Thai/Vietnamese in resource depth) |
| Tonality | Non-tonal (no lexical tone in modern standard Khmer) |
| Morphology | Isolating (Mon-Khmer pattern); reduplication common; limited inflection |
| Word order | SVO |
| Script(s) | Khmer script (Unicode block U+1780–U+17FF); no spaces between words (scriptio continua) |
| Notes | Khmer's lack of inter-word spaces makes tokenization significantly harder than space-delimited languages. Syllable segmentation (not word segmentation) is the correct unit for many NLP tasks. |

## Why Khmer is non-trivial to model

- **No whitespace word boundaries:** Khmer is written without spaces between words. Standard BPE tokenizers trained on space-tokenized text perform poorly — the tokenizer must be trained on Unicode-character or syllable-segmented input
- **Syllable structure:** Khmer uses a complex abugida system with stacked consonants, diacritical vowels, and subscript characters. Unicode rendering requires full support for the Khmer block (U+1780–U+17FF)
- **Fertility:** English-trained tokenizers can produce fertility ratios of 3–5x for Khmer, vs. ~1.2x for English. A mandatory fertility audit is the first Acquire-phase step
- **Script normalization:** The Khmer Unicode block includes multiple code points for visually identical characters in some fonts — NFC normalization is required; NFKC may collapse distinct characters

## Recommended env-var setup

No Khmer-specific lexicon is bundled. For production use:

```bash
export LEXICON_PATH=/path/to/your-khmer-lexicon.jsonl
```

Without this, skills fall back to the bundled 20-entry CC0 sample at `skills/linguistic-lexicon/samples/sample.jsonl`. The sample is sufficient for demos and integration tests.

Community lexicographic resources for Khmer include the Khmer Dictionary from the Buddhist Institute (public domain in Cambodia; verify local copyright terms) and the SEALANG Khmer dictionary project.

## 5-command invocation

```bash
# 1. Clone and enter repo
git clone https://github.com/Votee-AI/magic-linguistic-agent-skills.git
cd magic-linguistic-agent-skills

# 2. Install dependencies
pip install -r requirements.txt

# 3. Point at your Khmer lexicon (optional; falls back to CC0 sample if unset)
export LEXICON_PATH=/path/to/your-khmer-lexicon.jsonl

# 4. Link skills into Claude Code
ln -s "$(pwd)/skills" ~/.claude/skills/linguistic

# 5. Open Claude Code and ask:
#    "Help me build an NLP model for Khmer (khm)"
```

## Expected Phase Indicator output

When the orchestrator activates, the first substantive response includes a Phase Indicator:

```
[Phase: Scope | Language: Khmer (khm) | Resource Class: 3 | Skills routed: scope, scripts, ethics]
```

The orchestrator resolves `khm` / `khme1253`, assigns resource class 3, and routes to `linguistic-scripts` immediately alongside `linguistic-scope` — the Khmer script complexity requires the script policy to be established before any data decision is made.

## Downstream skill chain (Scope phase)

```
linguistic-orchestrator
  └─ linguistic-scope        — resolves khm / khme1253, Joshi class 3, typology vector
  └─ linguistic-scripts      — Khmer Unicode block policy; NFC normalization; syllable segmentation
       └─ linguistic-ethics  — FPIC check (Khmer: active community; national language of Cambodia)
```

After Scope exits, the Acquire phase typically routes:

```
linguistic-corpus   — OPUS Khmer, ALT (Asian Language Treebank), CC-Align khm shard
linguistic-bitext   — if MT is the goal; en-km from OPUS/FLORES
linguistic-tokenize — fertility audit; syllable-boundary tokenizer evaluation; vocab extension
linguistic-morph    — reduplication patterns; compound word segmentation
```

## Key decisions the scope phase makes for Khmer

1. **Tokenization unit:** Word segmentation requires a Khmer word-segmenter (e.g. KHMERNLTK or PyKhmer). Syllable segmentation is a simpler fallback and often preferred for subword models. The skill will recommend which to use based on the downstream task.
2. **Script normalization policy:** NFC required. The scope phase records this in `workspace_state.md` so all downstream skills apply it consistently. Applying NFKC without auditing the Khmer-specific implications can corrupt stacked consonant representations.
3. **Transfer source:** Thai (tha) and Vietnamese (vie) are geographically proximate but not typologically close to Khmer. mBERT and XLM-R provide the most reliable transfer base for class 3; the scope phase will flag if a Khmer-specific adapter exists on HuggingFace Hub.
4. **Eval benchmark:** FLORES-200 includes `khm_Khmr`. SEACrowd covers additional Khmer tasks. Use chrF++ as primary metric.

## Per-skill reference docs

- `skills/linguistic-orchestrator/SKILL.md` — pipeline shape and routing logic
- `skills/linguistic-scope/SKILL.md` — language disambiguation, Joshi classification, typology
- `skills/linguistic-scripts/SKILL.md` — Khmer Unicode block, syllable segmentation, normalization
- `skills/linguistic-tokenize/SKILL.md` — fertility audit, syllable-level tokenizer evaluation
- `skills/linguistic-ethics/SKILL.md` — FPIC, CARE principles for Southeast Asian language communities
- `skills/linguistic-morph/SKILL.md` — reduplication, compound segmentation

## See also

- `docs/ENV_VARS.md` — full env-var catalog including `LEXICON_PATH`
- `docs/INSTALL.md` — install matrix for Claude Code, Cursor, ADK, raw Python
- `docs/SYSREQS.md` — system requirements and optional deps
- `LICENSE-DATA.md` — bring-your-own data boundary explanation
