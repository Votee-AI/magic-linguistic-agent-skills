# Quickstart: Yoruba (yor)

A reproducible walkthrough for running the linguistic skill suite on Yoruba from a clean clone.

## Language profile

| Field | Value |
|---|---|
| ISO 639-3 | `yor` |
| Glottolog | `yoru1245` |
| Language family | Niger-Congo → Atlantic-Congo → Volta-Niger |
| Joshi resource class | ~2 (present in FLORES-200, NLLB, and AfroBench; limited parallel data; active NLP community via Masakhane) |
| Tonality | Tonal — 3-level tone system (high, mid, low) marked with diacritics |
| Morphology | Agglutinative-light; serial verb constructions; reduplication |
| Word order | SVO |
| Script(s) | Latin + diacritics (tone marks: acute ´, grave `, macron for mid is often unmarked); also uses underdot for open vowels (ẹ, ọ) |
| Notes | Tone diacritics are frequently dropped in informal digital text, creating a noisy corpus signal. Underdot characters (`ẹ`, `ọ`, `ṣ`) fall outside ASCII — Unicode normalization policy is essential. |

## Why Yoruba is non-trivial to model

- Tone diacritics are required for disambiguation (e.g. `oko` = canoe / husband / hoe, depending on tone) but are absent from much web-scraped text
- Standard English-trained subword tokenizers over-segment Yoruba serial verb constructions and tonal words — fertility audit is essential
- Class 2: limited parallel data means transfer from a typologically similar language (e.g. Igbo `ibo`, Fon `fon`) often beats direct fine-tuning from English
- AfroBench, AfroXLMR, and MasakhaNER are the canonical evaluation suites — not FLORES alone

## Recommended env-var setup

No Yoruba-specific lexicon is bundled (the bundled CC0 sample is language-agnostic). For production use:

```bash
export LEXICON_PATH=/path/to/your-yoruba-lexicon.jsonl
```

Without this, skills fall back to the bundled 20-entry CC0 sample at `skills/linguistic-lexicon/samples/sample.jsonl`. The sample is sufficient for demos and integration tests.

If you have a domain-specific Yoruba wordlist (e.g. from Yoruba WIKT or a community lexicography project), point `LEXICON_PATH` at it. See `docs/ENV_VARS.md` for the full precedence chain.

## 5-command invocation

```bash
# 1. Clone and enter repo
git clone https://github.com/Votee-AI/magic-linguistic-agent-skills.git
cd magic-linguistic-agent-skills

# 2. Install dependencies
pip install -r requirements.txt

# 3. Point at your Yoruba lexicon (optional; falls back to CC0 sample if unset)
export LEXICON_PATH=/path/to/your-yoruba-lexicon.jsonl

# 4. Link skills into Claude Code
ln -s "$(pwd)/skills" ~/.claude/skills/linguistic

# 5. Open Claude Code and ask:
#    "Help me build an NLP pipeline for Yoruba (yor)"
```

## Expected Phase Indicator output

When the orchestrator activates, the first substantive response includes a Phase Indicator:

```
[Phase: Scope | Language: Yoruba (yor) | Resource Class: 2 | Skills routed: scope, ethics]
```

The orchestrator resolves `yor` (not a macrolanguage — no disambiguation needed), assigns resource class 2, and immediately routes to `linguistic-ethics` alongside `linguistic-scope`. Class 2 languages require earlier and deeper ethics engagement than class 4–5 languages.

## Downstream skill chain (Scope phase)

```
linguistic-orchestrator
  └─ linguistic-scope        — resolves yor / yoru1245, Joshi class 2, typology vector
  └─ linguistic-ethics       — FPIC check; Masakhane community norms; data attribution
       └─ linguistic-scripts — Latin + diacritics; Unicode NFC; underdot policy
```

After Scope exits, the Acquire phase typically routes:

```
linguistic-corpus   — OPUS Yoruba, CC-Align yor shard, MENYO-20k, JW300
linguistic-bitext   — if MT is the goal; NLLB yor alignment
linguistic-morph    — serial verb constructions; reduplication morphology
linguistic-tokenize — fertility audit; BPE vocabulary extension for diacritics
```

## Key decisions the scope phase makes for Yoruba

1. **Diacritic policy:** Define upfront whether training data includes/excludes tone marks. Stripping diacritics for normalization destroys tonal information. A restoration model may be needed if working with noisy web-scraped text.
2. **Transfer source:** Igbo (ibo) and Fon (fon) are typologically closer than English. AfroXLMR or mDeBERTa (trained on African language mixes) often outperforms English-only transfer for class 2.
3. **Eval suite:** AfroBench (classification), MasakhaNER (NER), MAFAND-MT (translation) are the standard Yoruba benchmarks. FLORES-200 includes `yor_Latn` for MT.
4. **Ethics depth:** Class 2 requires a full Masakhane-style attribution checklist before publishing any derived model or dataset. Route to `linguistic-ethics` before any Release-phase action.

## Per-skill reference docs

- `skills/linguistic-orchestrator/SKILL.md` — pipeline shape and routing logic
- `skills/linguistic-scope/SKILL.md` — language disambiguation, Joshi classification, typology
- `skills/linguistic-ethics/SKILL.md` — FPIC, CARE principles, Masakhane attribution
- `skills/linguistic-scripts/SKILL.md` — diacritic normalization, Unicode block policy
- `skills/linguistic-morph/SKILL.md` — serial verbs, reduplication, UniMorph paradigms
- `skills/linguistic-tokenize/SKILL.md` — fertility audit, vocab extension for tonal diacritics

## See also

- `docs/ENV_VARS.md` — full env-var catalog including `LEXICON_PATH`
- `docs/INSTALL.md` — install matrix for Claude Code, Cursor, ADK, raw Python
- `docs/SYSREQS.md` — system requirements and optional deps
- `LICENSE-DATA.md` — bring-your-own data boundary explanation
