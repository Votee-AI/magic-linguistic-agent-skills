# linguistic-agent-skills

18 Claude Code Skills that bring computational-linguistics expertise to AI engineers building LLMs for low-resource languages — so the hard calls on tokenizer fertility, script normalization, ethics gating, and evaluation metrics don't get missed.

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-226%20passing-brightgreen.svg)](tests/e2e/scores.json)
[![Suite](https://img.shields.io/badge/suite-complete%20v1.0-success.svg)](docs/skill-judge-dashboard.md)
[![Score tier](https://img.shields.io/badge/score%20tier-A%E2%88%92%20%28102%2B%2F120%29-blueviolet.svg)](docs/skill-judge-dashboard.md)
[![Skill judge](https://img.shields.io/badge/skill--judge-8%20dim%20120pt%20rubric-lightgrey.svg)](https://github.com/softaworks/agent-toolkit/tree/main/skills/skill-judge)

> Sibling repo to [`magic-data-agent-skills`](https://github.com/Votee-AI/magic-data-agent-skills). Same structural pattern, different domain.

---

## What you get

Drop a target language into Claude and the orchestrator routes through a 5-phase pipeline — Scope, Acquire, Analyze, Evaluate, Release — delegating to the right specialist at each step. Every non-obvious decision point (URIEL transfer-source selection, NFC vs NFKC, BLEU vs chrF++ on morphologically-rich languages, FPIC for endangered-language data) is encoded in the skill that owns it.

**Example: routing a Cantonese (yue) LLM task**

```
User: "Help me build a Cantonese (yue) ASR + fine-tune pipeline."

[linguistic-orchestrator activates]
[Phase: Scope | Language: Cantonese (yue) | Resource Class: 3 | Skills routed: scope, scripts, ethics]

linguistic-scope:
  ISO 639-3: yue  Glottolog: cant1236
  Resource class (Joshi): 3 — "Rising Star"; FLORES-200 included, some benchmarks
  Typological outliers: 6-tone system (平上去入×陰陽), Cantonese-specific
    particles (呀/囉/喎/咋), classifier-heavy NP, SVO with optional topic-drop
  Script: Han (Traditional, U+4E00-U+9FFF) + Jyutping romanization
  Top transfer sources:
    1. Mandarin (cmn) — URIEL 0.21 — shared Han script, tonal, Class 5 data
    2. Min Nan (nan)  — URIEL 0.34 — Southern Min contact, tonal
    English            — URIEL 0.71 — NOT recommended as primary source

linguistic-scripts:
  Normalization: NFC (NEVER NFKC — collapses Han compat forms)
  Diacritics: PRESERVE — Jyutping tone numbers (jyu6 ping3) are semantic
  Romanization: Jyutping (preferred; more reversible than Yale)

linguistic-ethics:
  FPIC: standard (EGIDS 3 — provincial/national use)
  License audit: flag Bible-NLP Cantonese (CC-BY-SA propagates)
  Sacred-text gating: review any liturgical Cantonese text before training

linguistic-corpus → linguistic-tokenize → linguistic-transfer (LoRA r=32, all-linear)
  → linguistic-eval (CER primary for ASR; chrF++ for MT; MMS for class-3 ASR baseline)

Workspace state written. Next phase: Acquire.
```

---

## Install

### npx skills (recommended)

Compatible with the [open agent skills ecosystem](https://github.com/vercel-labs/skills):

```bash
# Install all MAGIC linguistic skills
npx skills add Votee-AI/magic-linguistic-agent-skills

# Install only specific skills (power users who know what they want)
npx skills add Votee-AI/magic-linguistic-agent-skills --skill linguistic-orchestrator
npx skills add Votee-AI/magic-linguistic-agent-skills --skill linguistic-scope --skill linguistic-tokenize

# Target a specific agent (Claude Code, Cursor, Windsurf, Codex, …)
npx skills add Votee-AI/magic-linguistic-agent-skills --agent claude-code

# Install globally (available across all projects)
npx skills add Votee-AI/magic-linguistic-agent-skills --global

# List / update / remove
npx skills list
npx skills update
npx skills remove linguistic-scope
```

> **Note on skill dependencies:** Unlike some skill suites, linguistic skills are NOT fully independent. Most specialist skills (`linguistic-scope`, `linguistic-tokenize`, `linguistic-corpus`, etc.) depend on `linguistic-orchestrator` for routing and workspace state. Per-skill install works for power users who know exactly which skill they need; **most users should install the full suite** to get correct routing behavior.

### Development setup (symlink)

For contributors or local development, symlink directly from a clone:

```bash
git clone https://github.com/Votee-AI/magic-linguistic-agent-skills linguistic-agent-skills
cd linguistic-agent-skills
ln -s "$(pwd)/skills" ~/.claude/skills/linguistic
ln -s "$(pwd)/commands" ~/.claude/commands/linguistic
```

Trigger by mentioning a target language ("help me build an LLM for Yoruba") or using a slash command (`/linguistic:lifecycle`, `/linguistic:status`, …).

## Bring Your Own Data

This repo's skill code is Apache-2.0. **Production-scale reference data is not bundled** — skills like `linguistic-lexicon` (multi-word expressions) and `linguistic-annotate` (Jyutping annotation) ship with tiny CC0 sample data for tutorials and tests; for real work you point them at your own data via env vars.

```bash
export JYUTPING_GLOSSARY_PATH=/path/to/glossary_v9.jsonl
export LEXICON_PATH=/path/to/your-lexicon.jsonl
```

Skills fall back to the CC0 sample if no env var is set (degraded but functional). Full pattern and currently-bundled file list at [`LICENSE-DATA.md`](./LICENSE-DATA.md).

---

## Quickstart — invoke linguistic-scope for Cantonese (yue) in 5 commands

```bash
# 1. Clone
git clone <repo-url> linguistic-agent-skills && cd linguistic-agent-skills

# 2. Install Python dependencies (optional — for local script helpers)
pip install -r requirements.txt

# 3. Symlink skills into Claude Code
ln -s "$(pwd)/skills" ~/.claude/skills/linguistic
ln -s "$(pwd)/commands" ~/.claude/commands/linguistic

# 4. Open Claude Code in your project and say:
#    "Help me build an LLM for Cantonese (yue) — starting from scope."

# 5. See the orchestrator emit a Phase Indicator and route to linguistic-scope:
#    [Phase: Scope | Language: Cantonese (yue) | Resource Class: 3 | Skills routed: scope, scripts, ethics]
```

---

## Skill catalog (18 skills, 5 phases)

| Phase | Skill | One-line purpose |
|---|---|---|
| **0 Entry** | **linguistic-orchestrator** *(entry point)* | Start here for any linguistic/NLP/LLM-for-low-resource-language task. Coordinates the 5-phase pipeline and routes to the right specialist skill. |
| **1 Scope** | linguistic-scope | Identify a target language precisely and set the strategic direction for any LLM/NLP project on it. |
| **1 Scope** | linguistic-scripts | Decide Unicode normalization policy, detect script confusables, recommend romanization/transliteration, and protect diacritics for the target language. |
| **1 Scope** | linguistic-tokenize | Audit tokenizer fertility for a target language and recommend SentencePiece config + vocab-extension strategy (FOCUS / OFA / HyperOfa) + byte-fallback policy. |
| **1 Scope** | linguistic-ethics | Apply CARE / FPIC / community-sovereignty / license-compliance / sacred-text gating across every linguistic project phase. |
| **2 Acquire** | linguistic-corpus | Curate monolingual corpora for a target language: catalog awareness (OLDI / CulturaX / MADLAD-400 / Glot500 / Wikipedia / Common Crawl), language-ID at paragraph granularity, Unicode-safe deduplication with MinHash, two-sided contamination audit, register-balance analysis. |
| **2 Acquire** | linguistic-bitext | Mine, align, filter, and synthesize parallel corpora for low-resource MT. |
| **2 Acquire** | linguistic-transfer | Plan cross-lingual adaptation of pretrained LLMs: LoRA / QLoRA / DoRA config (rank scales with typological distance), MAD-X / BAD-X adapter stacks, source-language selection via URIEL, tool selection (Unsloth vs LLaMA-Factory vs Axolotl). |
| **3 Analyze** | linguistic-morph | Morphological analysis for the target language: UniMorph paradigm lookup, SIGMORPHON segmenters, FST/HFST analyzer recommendations, morphology-aware data augmentation. |
| **3 Analyze** | linguistic-syntax | Universal Dependencies (UD) treebank usage, cross-lingual parser transfer (UDify, Trankit, stanza), and agreement-probe construction for grammatical-correctness evaluation. |
| **3 Analyze** | linguistic-annotate | Design, run, and audit annotation projects: guideline authoring methodology, IAA metric selection (Cohen κ, Fleiss κ, Krippendorff α, γ), adjudication workflow, active learning for sample selection. |
| **3 Analyze** | linguistic-semantics | Lexical + frame semantics for the target language: WordNet / Open Multilingual WordNet (OMW) coverage, FrameNet / PropBank-style SRL guidance, multi-word expressions (MWE / PARSEME). |
| **3 Analyze** | linguistic-discourse | Discourse-level analysis for the target language: choosing a discourse framework (RST / PDTB / SDRT / GUM), coreference (incl. zero-anaphora in pro-drop languages), discourse markers, and coherence-aware evaluation for long-context LLMs. |
| **3 Analyze** | linguistic-speech | Bridge field-linguistics annotation (ELAN, Praat, FLEx, SayMore) and audio data into ML pipelines (Lhotse, ESPnet, k2/icefall, MMS, Whisper). G2P / IPA workflows; low-resource ASR / TTS recipe selection. |
| **4 Evaluate** | linguistic-eval | Honest evaluation for low-resource LLMs: benchmark choice (FLORES+ / NTREX / Belebele / AfroBench / IndicXTREME / SEACrowd), metric choice (chrF++ / spBLEU / COMET / MetricX / GEMBA-MQM), BLiMP-style grammatical-knowledge probes, contamination check. |
| **4 Optional** | linguistic-codeswitch | Code-switching awareness for ML pipelines: Hinglish, Spanglish, Singlish, MSA + dialect Arabic, Mandarin + Cantonese alternation, and other bilingual / multilingual mixing. |
| **4 Optional** | linguistic-historical | Historical / comparative linguistics primitives for ML data augmentation: cognate sets across related languages, Swadesh lists for cheap bilingual-lexicon bootstrapping, regular sound-correspondence rules. |
| **4 Optional** | linguistic-lexicon | Lexicography for ML: dictionary-building methodology, sense splitting vs lumping decisions, MWE inventories for RAG glossary injection + MT post-edit, citation-form conventions, variant handling. |

---

## Pipeline

```mermaid
flowchart LR
    O([linguistic-orchestrator\nentry point]):::entry --> S

    subgraph S["Phase 1 · Scope"]
        S1[linguistic-scope]
        S2[linguistic-scripts]
        S3[linguistic-tokenize]
        S4[linguistic-ethics]
    end

    subgraph A["Phase 2 · Acquire"]
        A1[linguistic-corpus]
        A2[linguistic-bitext]
        A3[linguistic-transfer]
    end

    subgraph AN["Phase 3 · Analyze"]
        AN1[linguistic-morph]
        AN2[linguistic-syntax]
        AN3[linguistic-annotate]
        AN4[linguistic-semantics]
        AN5[linguistic-discourse]
        AN6[linguistic-speech]
    end

    subgraph E["Phase 4 · Evaluate + Release"]
        E1[linguistic-eval]
        E2[linguistic-ethics\nrelease gate]
    end

    subgraph OPT["Optional Mindset (Phase 4)"]
        OP1[linguistic-codeswitch]
        OP2[linguistic-historical]
        OP3[linguistic-lexicon]
    end

    S --> A --> AN --> E
    AN -.-> OPT
    E -.-> S

    classDef entry fill:#4a90d9,color:#fff,stroke:#2c6fad
    classDef optional fill:#f5f5f5,stroke:#bbb,stroke-dasharray:4 3
    class OPT,OP1,OP2,OP3 optional
```

Phases overlap and loop back — the orchestrator provides the **skeleton**; specialists own the content. Ethics gates fire at Scope (early awareness) and again at Release (final sign-off).

---

## Why this exists

Building an LLM for Yoruba, Khmer, Quechua, Cantonese, Twi, or any of the world's ~7,000 languages outside the English/Mandarin/Spanish frontier requires linguistic decisions that pure-ML engineers routinely miss: tokenizer fertility audits for agglutinative morphology, NFC vs NFKC for Arabic ligatures, BLEU's pathological behavior on morphologically-rich languages, FPIC and CARE principles for Indigenous data, transfer-source selection via URIEL typological distance, FLEx/ELAN/Praat ingestion of field data.

This suite captures that integration knowledge as agent skills — not introductions to linguistics (Claude already knows the textbooks), but the **non-obvious decision points** an experienced computational linguist applies when bridging linguistic theory to ML practice.

---

## Showcase

**cantopipe-demo** (showcase — sibling repo) is the live project that consumes both the `linguistic-agent-skills` and `magic-data-agent-skills` suites. It demonstrates an end-to-end Cantonese NLP pipeline built with these skills, from corpus acquisition through model evaluation.

Community-infrastructure work for the showcase is tracked under VOT-2113.

---

## Slash Commands

Run `/linguistic:help` or read `commands/linguistic/help.md`. Ten commands:

| Command | Purpose |
|---|---|
| `/linguistic:lifecycle` | Start or resume the full 5-phase pipeline |
| `/linguistic:explore` | Explore language resources for a target |
| `/linguistic:decide` | Surface a decision point and options |
| `/linguistic:propose` | Propose a change within OpenSpec workflow |
| `/linguistic:findings` | Summarize findings from the current phase |
| `/linguistic:review` | Review a skill output or artifact |
| `/linguistic:status` | Show current workspace state + phase |
| `/linguistic:spec` | Reference the OpenSpec for a change |
| `/linguistic:rollback` | Roll back to a prior decision in workspace_state |
| `/linguistic:help` | List all commands |

---

## OpenSpec Workflow

Changes are managed under `openspec/changes/` with the `[id]-[slug]/` naming pattern. Each change has `proposal.md`, `design.md`, `tasks.md`, `.openspec.yaml`, and `specs/<capability>/spec.md`.

**6 OpenSpec changes (phases 0–4):**

| Change | Phase | Skills |
|---|---|---|
| `0001-bootstrap-linguistic-skills` | 0 | orchestrator + scaffolding |
| `0002-foundational-modules` | 1 | scope, scripts, tokenize, ethics |
| `0003-data-acquisition-modules` | 2 | corpus, bitext, transfer |
| `0004a-linguistic-structure-modules` | 3a | morph, syntax, annotate |
| `0004b-linguistic-meaning-modules` | 3b | semantics, discourse, speech |
| `0005-evaluation-and-optional-modules` | 4 | eval (+ codeswitch/historical/lexicon optional) |

Each subsequent phase adds skills; the regression test (`tests/integration/test_regression.py`) protects earlier-phase skills at every merge.

---

## Quality Gates + Scoring

Every skill is gated by [skill-judge](https://github.com/softaworks/agent-toolkit/tree/main/skills/skill-judge) (8-dimension 120-point rubric):

| Skill tier | Required score | Per-dimension floors |
|---|---|---|
| Standard skills | ≥ B+ (96/120) | D1 ≥ 15, D3 ≥ 10, D4 ≥ 13, D5 ≥ 12 |
| Entry-point skills (orchestrator, scope, ethics, eval) | ≥ A− (102/120) | same |

Per-skill evals authored via Anthropic's `skill-creator` plugin (3 prompts default; 5 for A-tier). Baseline runs use the same model as the with-skill run for clean knowledge-delta signal. Pinned tool versions live in `openspec/config.yaml` and `tests/e2e/scores.json`.

**Live scores (snapshot 2026-04-23)** — see [`docs/skill-judge-dashboard.md`](docs/skill-judge-dashboard.md) for the full report and [`tests/e2e/scores.json`](tests/e2e/scores.json) for machine-readable totals:

| Tier | Skills | Score range |
|---|---|---|
| A− (≥ 102) | ethics (106), scope (105), transfer (105), eval (104), tokenize (104), scripts (104), corpus (103), annotate (103), bitext (102), morph (102), syntax (102), semantics (102), discourse (102), orchestrator (102) | 102–106 |
| A− (101) | speech | 101 |
| B+ (≥ 96, Mindset) | lexicon (98), codeswitch (97), historical (97) | 97–98 |

**Status: SUITE COMPLETE (2026-04-23)** — all 5 phases shipped. 226/226 tests passing.

---

## Repo Structure

```
linguistic-agent-skills/
├── skills/
│   ├── _linguistic_shared/            # interaction_utils.py, findings_presenter.py
│   ├── linguistic-orchestrator/       # entry point — Process pattern
│   ├── linguistic-scope/              # Phase 1
│   ├── linguistic-scripts/            # Phase 1
│   ├── linguistic-tokenize/           # Phase 1
│   ├── linguistic-ethics/             # Phase 1
│   ├── linguistic-corpus/             # Phase 2
│   ├── linguistic-bitext/             # Phase 2
│   ├── linguistic-transfer/           # Phase 2
│   ├── linguistic-morph/              # Phase 3a
│   ├── linguistic-syntax/             # Phase 3a
│   ├── linguistic-annotate/           # Phase 3a
│   ├── linguistic-semantics/          # Phase 3b
│   ├── linguistic-discourse/          # Phase 3b
│   ├── linguistic-speech/             # Phase 3b
│   ├── linguistic-eval/               # Phase 4
│   ├── linguistic-codeswitch/         # Phase 4 (optional Mindset)
│   ├── linguistic-historical/         # Phase 4 (optional Mindset)
│   └── linguistic-lexicon/            # Phase 4 (optional Mindset)
├── commands/linguistic/               # 10 slash commands
├── openspec/
│   ├── config.yaml
│   └── changes/                       # 6 OpenSpec changes (0001–0005)
├── tests/{unit,integration,e2e}/      # frontmatter, routing, regression, e2e
└── README.md
```

---

## Recommended Reading

The full canonical-sources list lives per-skill in `references/canonical_sources.md` (Phase 1+). Headline picks:

- Jurafsky & Martin, *Speech and Language Processing* (3rd ed., open access)
- Bender, *Linguistic Fundamentals for NLP I & II* (Morgan & Claypool)
- Stede, *Discourse Processing* (Morgan & Claypool) — for `linguistic-discourse`
- Gippert, Himmelmann & Mosel, *Essentials of Language Documentation*
- Croft, *Typology and Universals*; Dryer & Haspelmath, *WALS*; Skirgård et al., *Grambank*
- Costa-jussà et al., *No Language Left Behind* (NLLB paper, blueprint for low-resource MT)
- Joshi et al., *The State and Fate of Linguistic Diversity and Inclusion in the NLP World* (ACL 2020)
- Atkins & Rundell, *The Oxford Guide to Practical Lexicography*
- Artstein & Poesio, *Inter-Coder Agreement for Computational Linguistics*

## Support

- Installation / usage questions → [GitHub Discussions](https://github.com/Votee-AI/magic-linguistic-agent-skills/discussions)
- Reproducible bug reports → [GitHub Issues](https://github.com/Votee-AI/magic-linguistic-agent-skills/issues)
- Full support matrix → [`.github/SUPPORT.md`](.github/SUPPORT.md)
- Security disclosures → [`SECURITY.md`](SECURITY.md)

---

## Contributing

The suite is complete; contributions now focus on bug fixes, score improvements, and the occasional 19th-skill addition. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full developer handbook — dev setup, local pre-push checks (strict-mode lint), OpenSpec workflow, scores.json conventions, the skill-judge rubric, anti-patterns + P1 lessons, and a glossary of linguistic terms.

TL;DR for a typical bug-fix PR: install requirements, run `ruff check --fix . && mypy skills/ tests/ --ignore-missing-imports && pytest tests/ -q` locally, follow the OpenSpec convention in `openspec/changes/<NNNN>-<slug>/`, and open a PR.

---

## License

Apache-2.0; see [LICENSE](LICENSE). Data licenses are per-file; see [LICENSE-DATA.md](LICENSE-DATA.md) (added via VOT-2107 — link resolves when that PR lands on `dev`).
