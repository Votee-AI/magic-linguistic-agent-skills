# Contributing to `linguistic-agent-skills`

> **Last updated:** 2026-04-24

Welcome. This is the canonical developer handbook for the suite. Conventions accumulated across 18 archived OpenSpec changes are consolidated here so you do not have to spelunk through the archive to discover them. This file replaces the prior 58-line CONTRIBUTING.md, which predated most of the conventions below.

---

## 1. Project state + how to read this guide

The suite is **complete**: 18 Claude Code Skills (14 specialists + 1 orchestrator + 3 Mindset stubs), 349 tests passing on Python 3.10/3.11/3.12, strict-mode lint (ruff + mypy) blocking PRs, all 5 phases (Scope → Acquire → Analyze → Evaluate → Release) shipped. See [`docs/skill-judge-dashboard.md`](docs/skill-judge-dashboard.md) for the live skill-judge scores and [`tests/e2e/scores.json`](tests/e2e/scores.json) for the machine-readable totals.

The contributor profile this guide is written for:

| You are likely... | Read sections... |
|---|---|
| Fixing a bug in an existing skill | **TL;DR**: 2 (setup), 3 (pre-push), 4 (OpenSpec) |
| Improving a skill-judge score (lifting D5, etc.) | 5 (scores.json), 8 (rubric), 4 (OpenSpec) |
| Adding a 19th skill (NER, language-id, etc.) | 6 (skill-authoring tutorial), 7 (5-phase pipeline), 8 (rubric), then 4 (OpenSpec) |
| Just trying to understand the architecture | 1 (this section), 7 (5-phase), 8 (rubric), 9 (P1 lessons) |

Sections **2-3-4 are essential** — every PR touches them. Sections **5-9 are convention codification** — consult on demand. **Section 10 is a glossary** — for linguistic terms you do not recognize.

If you find this guide drifting out of date, file an issue or open a small PR. The handbook should be **bundled** with the change that introduces a new convention, not added as a follow-up.

---

## 2. Dev setup

### Clone + venv

```bash
git clone https://github.com/Votee-AI/magic-linguistic-agent-skills.git linguistic-agent-skills
cd linguistic-agent-skills
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

`requirements.txt` pins `pytest`, `pyyaml`, `ruff>=0.4,<0.5`, `mypy>=1.10,<2.0`, and `types-PyYAML>=6.0,<7.0`. Local Python 3.10+ is required (the pytest matrix runs 3.10/3.11/3.12; the lint job runs on 3.12).

### Install the suite as Claude Code skills

```bash
ln -s "$(pwd)/skills" ~/.claude/skills/linguistic
ln -s "$(pwd)/commands" ~/.claude/commands/linguistic
```

After symlinking, mention a target language ("help me build an LLM for Yoruba") in any Claude Code session and the orchestrator routes to the right specialist.

### IDE recommendations

| Editor | Recommended extensions |
|---|---|
| VSCode | Python (ms-python.python), Ruff (charliermarsh.ruff), mypy (ms-python.mypy-type-checker) |
| PyCharm | built-in Python interpreter pointing at `.venv/bin/python`; install Ruff plugin from JetBrains marketplace |
| Vim/Neovim | `ruff-lsp` via your LSP setup (mason-lspconfig, etc.) |

We do **not** commit `.vscode/settings.json` or `.idea/` config — IDE configuration is per-developer.

### Verify your environment

```bash
ruff --version          # 0.4.x or 0.5.x
mypy --version          # 1.10+
pytest --version        # 7.0+
python3 -c "import yaml; print(yaml.__version__)"  # 6.0+
openspec --version      # any recent
```

---

## 3. Local pre-push checks

Strict-mode CI blocks merge on any ruff or mypy violation. Run locally before push:

```bash
ruff check --fix . && \
  mypy skills/ tests/ --ignore-missing-imports && \
  pytest tests/ -q
```

Expected output: `All checks passed!`, `Success: no issues found in 78 source files`, `349 passed`.

### What "strict mode" means for you

- **Ruff**: rules `E,F,I` are enforced. New violations fail CI. Run `ruff check --fix .` locally — most issues auto-fix.
- **Mypy**: `--ignore-missing-imports` is set; `python_version = "3.10"`. New type errors fail CI. Common fix: add an explicit type annotation or `cast(...)` at the offending line.
- **Pytest**: 349 tests across `tests/{unit,integration,e2e}`. Adding a script under `skills/<x>/scripts/` requires a corresponding `tests/unit/test_<basename>.py` (the discovery test enforces).

### The `# noqa` rationale convention

When a line legitimately must violate a ruff rule (long URL, table comment, intentional one-liner), use:

```python
foo = "very long line that legitimately cannot be wrapped..."  # noqa: E501  # long URL in docstring example
```

**Convention from 0016**: every `# noqa` MUST include an inline reason comment (`# noqa: E501  # <reason>`). Bare `# noqa` is forbidden — verifiable via `grep -rE "# noqa: [A-Z][0-9]+\s*$" skills/ tests/`.

### When `ruff format` reformats files

`ruff format` is **not** committed-on-save convention; it is a one-shot tool. If you run `ruff format` and see a 100+-file diff, commit the reformat as a separate logical commit (e.g., `ruff: format reflow (no behavior change)`) so reviewers can diff it independently from your behavioral changes.

### Commit style

- Conventional message; first line ≤ 72 chars.
- Subject prefixes: `<change-id>:` for OpenSpec-driven changes (e.g., `0016: lint cleanup …`); `Refresh:` for snapshot updates; bare imperative for everything else.
- Sign as your personal identity (NOT an organizational name) — author is captured in git config.

---

## 4. OpenSpec workflow

Every behavioral change to the suite goes through OpenSpec. The convention:

```
openspec/changes/NNNN-slug/
├── proposal.md         # WHY + WHAT CHANGES + non-goals + capabilities + impact + acceptance criteria
├── design.md           # decision summary + alternatives + per-decision rationale
├── tasks.md            # checklist of concrete subtasks
└── specs/
    └── <capability>/
        └── spec.md     # delta against the existing capability (ADDED/MODIFIED/REMOVED Requirements)
```

### Picking the change ID

Sequential. Latest archived is `0018-contributing-handbook` (the change that authored this very file). Next change is `0019-...`. Skip a number only if a slot is reserved for a downstream parallel change.

### Spec delta format (strict)

`specs/<capability>/spec.md` MUST use the strict ADDED/MODIFIED/REMOVED format:

```markdown
# Spec Delta: <capability> (<short-description>)

## ADDED Requirements

### Requirement: Short imperative title
The system SHALL <do something>. Use SHALL or MUST in the description (the validator enforces this).

#### Scenario: Concrete behavior
- **WHEN** <trigger>
- **THEN** <expected outcome>
- **AND** <additional outcome>

## MODIFIED Requirements

### Requirement: <exact existing header from openspec/specs/<capability>/spec.md>
Rewritten requirement text.

#### Scenario: ...

## REMOVED Requirements

### Requirement: <exact existing header>
**Reason**: why this requirement no longer applies.
```

The validator checks: every ADDED/MODIFIED requirement contains "SHALL" or "MUST"; every requirement has at least one `#### Scenario:` block; MODIFIED/REMOVED headers must exactly match an existing requirement in the capability's main spec.

### Validate before committing

```bash
openspec validate <change-id>
```

Common errors:
- `No delta sections found` → spec.md missing `## ADDED Requirements` header
- `must contain SHALL or MUST` → requirement description uses MAY/SHOULD; tighten it
- `MODIFIED ... not found` → header doesn't match exactly an existing requirement; fix the header

### Archive command — the `--yes` vs `--skip-specs --yes` rule

This is the most painful nuance. The rule:

- **`openspec archive <id> --yes`** — use this for new changes. The CLI auto-syncs the deltas in `specs/<capability>/spec.md` into `openspec/specs/<capability>/spec.md`.
- **`openspec archive <id> --skip-specs --yes`** — use only for legacy changes whose specs use informal markdown (not the strict format above).

**Iter history as evidence**: changes 0001-0005 (the initial phase pipeline) used informal spec format and were archived with `--skip-specs --yes`. Changes 0007-0018 use the strict format and are archived with `--yes` (spec-sync runs).

**Default for new changes**: `--yes`. Only fall back to `--skip-specs --yes` if `openspec validate` flags your spec.md as informal.

### Worked example: a recent archived change

See `openspec/changes/archive/2026-04-24-0007-ci-lint-typecheck-gate/` for an end-to-end example: 4 files (proposal/design/tasks/specs), strict spec format, CI-verified, archived with `openspec archive 0007-ci-lint-typecheck-gate --yes`.

### Capability mapping

| Capability | Lives at | Add new requirements when... |
|---|---|---|
| `ci-quality` | `openspec/specs/ci-quality/spec.md` | Touching CI workflow, lint, or score-floor gating |
| `script-tests` | `openspec/specs/script-tests/spec.md` | Touching `tests/unit/` smoke-test infrastructure |
| `documentation-currency` | `openspec/specs/documentation-currency/spec.md` | Touching README, docs, or this CONTRIBUTING.md |
| `orchestrator-routing` | `openspec/specs/orchestrator-routing/spec.md` | Touching orchestrator triage / routing decisions |
| `ipa-validation` | `openspec/specs/ipa-validation/spec.md` | Touching `linguistic-speech` IPA inventories |
| `alignment-scoring` | `openspec/specs/alignment-scoring/spec.md` | Touching `linguistic-bitext` length-ratio bounds |
| `score-floor-gating` | `openspec/specs/score-floor-gating/spec.md` | Touching scores.json schema or floor enforcement |
| `shared-libs` | `openspec/specs/shared-libs/spec.md` | Touching `_linguistic_shared/` (lang_codes, ISO data) |

If your change does not fit an existing capability, propose a new one in your design.md with a name + rationale.

### Cross-skill reference stubs

When a SKILL.md cites another skill's reference file (e.g., `skills/linguistic-corpus/references/contamination_audit.md`), add a stub file at `skills/<this-skill>/references/<file>.md` that points to the canonical source. The structural test `test_referenced_references_exist` requires every `references/foo.md` mention in a SKILL.md to resolve locally; stubs avoid duplication while keeping the test passing. Convention from the 0005-evaluation-and-optional-modules round.

---

## 5. scores.json + scores_changelog conventions

`tests/e2e/scores.json` is the canonical record of every skill's live skill-judge score. Schema per skill:

```json
{
  "linguistic-<name>": {
    "iter-N-live": {
      "total": <int>,
      "dims": {"D1": <int>, "D2": <int>, ..., "D8": <int>},
      "grade": "A | A- | B+ | B | C",
      "target_grade": "A- | B+",
      "target_score": <int>,
      "delta_vs_target": <int>,
      "per_dim_floors_met": <bool>,
      "method": "live-skill-judge | live-subagent | simulated",
      "verdict": "SHIP | SHIP_AS_IS | SHIP_WITH_BUG_FIX | ITERATE | REJECT",
      "note": "<one-liner>",
      "timestamp": "YYYY-MM-DD"
    }
  }
}
```

### Per-tier floors

| Tier | target_score | Per-dim floor (D1, D3, D4, D5) |
|---|---|---|
| A− (orchestrator + 14 specialists) | 102 | D1≥15, D3≥10, D4≥13, D5≥12 |
| B+ Mindset (codeswitch, historical, lexicon) | 96 | D1≥13, D3≥10, D4≥13, D5≥10 |
| Speech (intentional current floor) | 101 | D1≥15, D3≥10, D4≥13, D5≥12 (aspiration is 102; raise via dedicated improvement PR) |

The `target_score` floors are enforced by `tests/unit/test_scores_floors.py` (parametrized over all 18 skills). The test asserts `total >= target_score AND per_dim_floors_met is True` per skill.

### The scores_changelog gaming-guard (0013)

If you modify any `target_score` field in `scores.json`, you MUST add a corresponding entry to `tests/e2e/scores_changelog.md`:

```markdown
## YYYY-MM-DD — <skill> <field> X→Y — <one-line rationale>
```

Example:

```markdown
## 2026-04-24 — linguistic-speech target_score 101→102 — re-eval after canonical_sources MANDATORY READ injection lifted D1 16→17
```

`tests/e2e/test_scores_changelog_required.py` enforces this. Without an entry, your PR's CI fails red. The check uses `git diff main -- tests/e2e/scores.json`; if any `target_score` line is modified, a same-date changelog entry must exist mentioning either `target_score` or `per_dim_floors_met`.

### When to update scores.json

- After a live skill-judge re-eval completes — bump `total`, `dims`, `verdict`, add a new `iter-N-live` block.
- After an improvement PR ships — update `target_score` + add changelog entry only if you are intentionally raising the floor.
- After a P1 fix — update `verdict` + `note`; do not change `target_score` unless the fix lifts the score above the current target.

---

## 6. Skill authoring tutorial — `linguistic-tokenize` as exemplar

A skill is a markdown SKILL.md + supporting references + scripts + evals. We walk through `linguistic-tokenize` (A-tier, 104/120 live score) as the canonical example.

### Skill directory layout

```
skills/linguistic-tokenize/
├── SKILL.md                                 # the skill itself (Anthropic Claude Code Skill format)
├── references/
│   ├── canonical_sources.md                 # external links + dating
│   └── ...                                  # additional reference docs
├── scripts/
│   ├── fertility_audit.py                   # CLI tool
│   ├── sample_segmenter.py
│   └── vocab_coverage.py
└── evals/
    └── evals.json                           # 3-5 prompts with assertions
```

### Step 1 — author SKILL.md

Frontmatter (YAML) is mandatory:

```yaml
---
name: linguistic-tokenize
description: <triggers + use cases + non-triggers, densely encoded>
metadata:
  domain: linguistics
  phase: 1
---
```

Body sections (skill-creator convention): trigger description, when-to-use, key knowledge, decision tree, anti-patterns (NEVERs), MANDATORY READ pointers, output format, example.

### Step 2 — author references/canonical_sources.md

External links (papers, libraries, datasets) with dating. Per the suite-wide pattern, this file is **the** dating + provenance doc. SKILL.md should `MANDATORY READ` it explicitly (this lifts D5 from 11 to 12 — the Quechua + Yoruba + orchestrator P1s all originated in skipped MANDATORY READ blocks). See Section 9 for the lessons.

### Step 3 — author scripts/

Each script is a standalone CLI: `argparse`, JSON output, structured exit codes (0 = success, 1 = error, 2 = stub-not-yet-implemented). See `skills/linguistic-tokenize/scripts/fertility_audit.py` for the canonical example.

### Step 4 — author evals/evals.json

A-tier skills get 5 prompts; B+ skills get 3. Each prompt has `must_contain` / `must_not_contain` / `max_length_words` assertions. See `skills/linguistic-tokenize/evals/evals.json` for the canonical example.

### Step 5 — register in tests

- Add an entry to `tests/integration/test_regression.py::SHIPPED_SKILLS`.
- Add a smoke test per script under `tests/unit/test_<basename>.py` (the discovery test in `tests/unit/test_discovery.py` enforces parity).

### Step 6 — register in scores.json

After a skill-judge eval completes, add a new entry to `tests/e2e/scores.json` with the schema from Section 5 + add an entry to `tests/e2e/scores_changelog.md` if you are setting a `target_score`.

### Step 7 — OpenSpec change

Wrap the skill addition in an OpenSpec change per Section 4. Capability assignment: usually a new capability per skill (`<skill-name>`); for refinements, extend the existing capability.

---

## 7. 5-phase pipeline reference

The suite is organized around a 5-phase pipeline. Canonical definitions live in `skills/linguistic-orchestrator/references/pipeline_phases.md`.

| Phase | Skills | Goal | Cross-skill handoff |
|---|---|---|---|
| **Scope** | scope, scripts, tokenize, ethics | Identify language, resource class, typology, script policy, ethics seed | scope → scripts (script policy) → tokenize (vocab strategy) → ethics (community contact) |
| **Acquire** | corpus, bitext, transfer | Mono + parallel data acquisition; vocab/adapter strategy | corpus → bitext (parallel mining) → transfer (adapter planning) |
| **Analyze** | morph, syntax, annotate, semantics, discourse, speech | Linguistic-layer analysis as needed for the project | optional/conditional; field-data project routes to speech; treebanking routes to syntax + annotate |
| **Evaluate** | eval | Honest metrics for the target language | gates Release; cycles back to Acquire if metrics are weak |
| **Release** | ethics (final gate) | License, attribution, community sign-off | terminal phase; ethics has authority to block release |

**Phase transitions** are tracked in `workspace_state.md` (per-project). The orchestrator writes `## Phase: <name>` entries; subsequent sessions read them to resume mid-pipeline.

**In-domain-no-match fallback** (from 0010): if a query is in-linguistic-domain but no single skill matches, the orchestrator decomposes into sub-tasks and routes to ≥2 nearest skills with explicit "partial match" caveat. If <2 partial matches exist, the orchestrator refuses + logs a `## Skill-gap candidate:` entry to `workspace_state.md`.

See `skills/linguistic-orchestrator/references/routing_logic.md` for the full routing decision tree.

---

## 8. skill-judge rubric (8 dimensions)

Live skill-judge evaluation uses an 8-dimension 120-point rubric from [softaworks/agent-toolkit/skills/skill-judge](https://github.com/softaworks/agent-toolkit/tree/main/skills/skill-judge).

| Dim | Name | Max | Description |
|---|---|---|---|
| D1 | Knowledge Delta | 20 | Does the skill unlock answers a baseline (no-skill) agent cannot reach? |
| D2 | Mindset + Procedures | 15 | Are the agent's procedures concrete, named, and ordered? |
| D3 | Anti-Pattern Quality | 15 | Are the NEVERs sharp, non-overlapping, and load-bearing? |
| D4 | Spec / Description | 15 | Does the SKILL.md description densely encode triggers + use cases + non-triggers? |
| D5 | Progressive Disclosure | 15 | Are references reachable from SKILL.md via MANDATORY READ pointers? |
| D6 | Freedom Calibration | 15 | Does the skill leave room for agent judgment where appropriate? |
| D7 | Pattern Recognition | 10 | Does the chosen skill pattern (Mindset/Tool/Process/Philosophy/Navigation) fit the domain? |
| D8 | Practical Usability | 15 | Do the scripts execute cleanly + produce orchestrator-consumable output? |

### Per-tier per-dim floors

| Tier | D1 | D3 | D4 | D5 |
|---|---|---|---|---|
| A− (Standard, including orchestrator) | ≥15 | ≥10 | ≥13 | ≥12 |
| B+ (Mindset stubs) | ≥13 | ≥10 | ≥13 | ≥10 |

If any per-dim floor fails, `per_dim_floors_met` becomes false and `tests/unit/test_scores_floors.py` blocks merge.

### Live-vs-simulated calibration lessons

When live-eval ran on the 18 shipped skills, the consistent over-credit patterns were:

- **D1 ceiling at 17**: simulated scoring saturated at D1=18 too eagerly; live rubric pushes back to 17 unless EVERY claim has both a numerical anchor AND a named comparator (e.g., "BLEU underperforms chrF++ by 4-7 points on Yoruba per Costa-jussà 2022" — both number AND citation).
- **D5 −1 on canonical_sources**: a suite-wide pattern. If `canonical_sources.md` is not MANDATORY-READ-injected from SKILL.md, live D5 drops by 1. Fix: add a "## Refresh / canonical sources" section to SKILL.md with explicit MANDATORY READ pointer.
- **D3 duplications**: NEVERs that restate body content (e.g., NEVER strip Yoruba diacritics + body table noting tone-strip is a known failure mode) get penalized. Each NEVER should be load-bearing on its own.

### Refreshing pinned tooling

Cached snapshots (datasets, model versions, SOTA tools) live in `references/canonical_sources.md` per skill, plus pinned versions in `openspec/config.yaml` and `tests/e2e/scores.json`. Refresh procedure (per skill):

1. Update `_SIGNALS` / cached tables in scripts.
2. Update `references/canonical_sources.md` with new dates + links.
3. Bump `snapshot_date` in script outputs.
4. Re-run skill-creator evals if rubric impact suspected.
5. Update `tests/e2e/scores.json` + skill-judge report under `tests/e2e/skill-judge-reports/`.
6. If `target_score` changes, add `tests/e2e/scores_changelog.md` entry per Section 5.

---

## 9. Anti-patterns + lessons from the three fixed P1 bugs

Each fixed P1 illustrates a defect class that simulated/structural tests missed. Below: defect → root cause → CI-testable check that catches the class now.

### P1-A: `lang_codes.py` Quechua macrolanguage subtag missing `macrolang` field

- **Defect**: `is_macrolanguage('Quechua')` returned `False` because Quechua subtag records (`quz`, `quy`, `quh`) lacked `macrolang='que'`. The structured stop-gate (exit code 3) silently failed for Quechua/Pashto/Sami despite their inclusion in the SKILL.md trigger list.
- **Root cause**: hand-curated dict; the `macrolang` field was forgotten on subtag records during the initial Phase 1 authoring. Simulated tests only checked record existence, not the field's presence.
- **Test that catches the class now**: `tests/unit/test_lang_codes_iso_validity.py::test_subtag_records_have_macrolang_link` asserts each subtag (gax, plt, npi, khk, quz, quy, quh) points to a real macrolang record.

### P1-B: `ipa_validate.py` Yoruba inventory mixed orthographic Latin + IPA

- **Defect**: the Yoruba `_IPA_INVENTORY['yor']['phonemes']` set silently mixed orthographic Latin (`á à ē ó ọ ẹ ṣ`) with IPA (`ɔ ɛ ʃ ŋ ɲ ɡ`) without explicit declaration. The flagship eval-#3 minimal pair `"ọkọ̀"` returned `valid: false`.
- **Root cause**: hand-curation drift across 14 language inventories; no audit mechanism for "is this codepoint mix intentional or a typo?" Simulated tests only checked structural validity, not codepoint composition.
- **Test that catches the class now**: `tests/unit/test_ipa_validate.py::test_self_test_passes_all_inventories` runs `ipa_validate.py --self-test` which classifies every codepoint by Unicode block and fails if any inventory contains undeclared cross-block codepoints. The `_self_test_fails_when_inventory_corrupted` test injects a hostile codepoint via monkeypatch and asserts the self-test catches it.

### P1-C: `linguistic-orchestrator/SKILL.md` missing MANDATORY READ injection

- **Defect**: `SKILL.md` referenced `references/routing_logic.md` and `references/pipeline_phases.md` in prose but never as MANDATORY READ blocks. D5 (Progressive Disclosure) scored 11/15 vs floor 12. `per_dim_floors_met` was false.
- **Root cause**: pattern-fit oversight; the orchestrator was authored as a Process skill but the referencing convention from the skill-judge rubric (MANDATORY READ at every decision point) was applied inconsistently.
- **Test that catches the class now**: `tests/unit/test_scores_floors.py` asserts `per_dim_floors_met is True` per skill. Any future skill that ships with a per-dim floor failure (D5 or otherwise) blocks CI.

### General prevention principles

1. **For data structures with optional-but-meaningful fields** (e.g., `macrolang`, `orthographic_block`): add a self-test or invariant assertion that fails-fast on missing fields.
2. **For per-language inventories**: audit codepoint composition programmatically; do not trust visual inspection.
3. **For SKILL.md authoring**: every reference doc cited in body text must also appear in a MANDATORY READ block. Rule of thumb: if it's important enough to mention, it's important enough to surface.

---

## 10. Glossary

Linguistic terminology used across the suite. Each entry is intentionally brief; follow the link for depth.

| Term | Brief definition | Authoritative link |
|---|---|---|
| **Joshi class (0-5)** | Resource-class taxonomy from Joshi et al. (ACL 2020); 0 = Left-Behinds, 5 = Winners | [Joshi 2020](https://aclanthology.org/2020.acl-main.560/) |
| **IPA** | International Phonetic Alphabet — universal phonetic notation; used by `linguistic-speech` for transcription validation | [IPA Chart](https://www.internationalphoneticassociation.org/content/ipa-chart) |
| **EGIDS** | Expanded Graded Intergenerational Disruption Scale; vitality scale for endangered languages (0 = International, 10 = Extinct) | [Lewis & Simons 2010](https://www.ethnologue.com/about/language-status) |
| **FPIC** | Free, Prior, and Informed Consent — the ethics principle for working with Indigenous data; `linguistic-ethics` enforces | [UN Declaration on the Rights of Indigenous Peoples Art. 19](https://www.un.org/development/desa/indigenouspeoples/declaration-on-the-rights-of-indigenous-peoples.html) |
| **CARE** | Collective benefit, Authority to control, Responsibility, Ethics — Indigenous data sovereignty principles complementing FAIR | [GIDA CARE](https://www.gida-global.org/care) |
| **URIEL** | Typological feature database from CMU; `linguistic-scope` uses URIEL distance for transfer-source recommendation | [URIEL @ CMU](http://www.cs.cmu.edu/~dmortens/projects/7_project/) |
| **FLORES+** | Multilingual MT benchmark (~200 languages) from Meta; canonical eval for low-resource MT in `linguistic-eval` | [FLORES+ on HF](https://huggingface.co/datasets/openlanguagedata/flores_plus) |
| **BPE** | Byte-Pair Encoding — subword tokenization algorithm (Sennrich et al. 2016); discussed in `linguistic-tokenize` | [Sennrich 2016](https://aclanthology.org/P16-1162/) |
| **Glottolog** | Catalog of world's languages with stable Glottocode IDs; `linguistic-scope` uses Glottocodes alongside ISO 639-3 | [Glottolog.org](https://glottolog.org/) |
| **ISO 639-3** | 3-letter language code standard (~7900 codes); bundled snapshot at `skills/_linguistic_shared/data/iso_639_3_snapshot.tsv` | [SIL ISO 639-3](https://iso639-3.sil.org/) |
| **MMS** | Massively Multilingual Speech (Meta, 2023) — ASR/TTS models covering 1107 languages; `linguistic-speech` recommends for class 0-1 | [MMS paper](https://arxiv.org/abs/2305.13516) |
| **chrF++** | Character n-gram F-score with word-order penalty; preferred MT metric over BLEU for morphologically-rich languages | [Popović 2017](https://aclanthology.org/W17-4770/) |
| **Macrolanguage** | ISO 639-3 grouping of mutually-(un)intelligible varieties (e.g., Arabic `ara` covers MSA, Egyptian, Levantine); always disambiguate before NLP | [SIL macrolanguage policy](https://iso639-3.sil.org/about/scope#Macrolanguages) |
| **NLLB-200** | No Language Left Behind — Meta's 200-language MT model + datasets (FLORES-200, MADLAD); reference for low-resource pipelines | [NLLB on Github](https://github.com/facebookresearch/fairseq/tree/nllb) |

---

If a term is missing or a link is broken, file an issue or open a PR. The glossary intentionally caps around 15 entries — past that, we move to a `docs/glossary.md` split.

---

## 11. Contributor License Agreement (CLA) + DCO sign-off interim

### Posture: CLA is the target; DCO sign-off is the interim mechanism

A **Contributor License Agreement** is under development (tracked in VOT-2106 follow-ups). Until it is finalized and approved by legal counsel, contributions are accepted under the Apache License 2.0 terms in [LICENSE](LICENSE). Contributors retain their copyright during this interim period. Once the CLA lands, all new contributions will require sign-off; prior contributions are not retroactively affected.

This mirrors the pattern adopted by the sibling Votee project [Beever Atlas](https://github.com/beever-ai/beever-atlas) (RES-232) — same two-phase rollout, same interim DCO mechanism, same target end-state. The intent is that all Votee-AI-maintained repos converge on the same CLA infrastructure (cla-assistant.io or equivalent) when it lands.

### Interim mechanism: DCO sign-off (honor system)

Every commit MUST be signed off to certify your right to contribute under the project license. This follows the [Developer Certificate of Origin 1.1](https://developercertificate.org/).

Add a `Signed-off-by` trailer automatically with:

```bash
git commit -s -m "your commit message"
```

This appends:

```
Signed-off-by: Your Name <your@email.com>
```

The name + email must match your git config (`git config user.name` + `git config user.email`).

### What signing means

Per https://developercertificate.org/, signing certifies that:

1. You wrote the contribution, OR
2. You're submitting contributions you have the right to submit under the project's open-source license, AND
3. Your contribution may be redistributed indefinitely under the project's license

### Enforcement

DCO sign-off is currently honor-system; CI enforcement will land alongside the CLA-bot in a follow-up PR. Until then, maintainers spot-check the sign-off trailer during review.

### Target state (post-CLA)

- Per-repo CLA-bot wired to cla-assistant.io (or equivalent), gating PR merge on signed CLA
- Contributors sign once per Votee AI organisation; signature applies across `magic-*` family + Beever Atlas
- Existing contributions (pre-CLA) remain under Apache-2.0 with retained-copyright posture; not retroactively re-licensed
- Follow-up tracked under VOT-2106 closure tasks + Beever's RES-232

## 12. Triage rhythm + SLA

The suite has a single maintainer today (low bus factor — flagged honestly). To stay responsive without burning out:

- **First-touch SLA: 5 business days.** Every new issue, PR, and Discussion post is acknowledged within 5 business days, even if the substantive response takes longer.
- **Stale-bot policy:** Issues with no activity for 90 days are auto-tagged `stale`. After another 14 days with no response from the original poster, they auto-close with a "please reopen if still relevant" message. PRs follow the same cadence but with a 60 / 14 split (PRs decay faster than feature requests).
- **Triage labels:** `bug` (broken thing), `proposal` (new capability — gates on OpenSpec change), `question` (redirected to Discussions), `help wanted` (maintainer is open to a PR but won't author), `good first issue` (small scope, clear path).
- **PR review depth:** Substantive code changes get full review (logic + tests + lint + docs); typo / one-line fixes get a sanity check and quick merge. PRs that touch any `skills/<name>/SKILL.md` get extra attention — that file is the primary contract surface.
- **Escalation:** If a maintainer-blocker persists more than 2 weeks, the original poster can post a polite ping on the issue / PR. The maintainer will at minimum re-acknowledge with a current status.

The goal: signal that the project is maintained without overcommitting to response times the maintainer can't sustain. If the maintainer is on vacation or otherwise unavailable for >7 days, expect a heads-up notice pinned to the repo.
