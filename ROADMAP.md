# Roadmap

> Where the suite is going beyond v1.0. **Not a commitment — a direction.** Plans
> shift based on what users ask for (file a Discussion in the **Languages** or
> **Show and tell** category) and what reviewers find in the existing skills.

---

## Current state (v1.0)

- 18 linguistic skills shipped — 1 orchestrator + 14 fully-authored specialists +
  3 optional Mindset modules (`codeswitch`, `historical`, `lexicon`). All A− tier
  or better against the 8-dimension 120-point skill-judge rubric. 349 tests
  passing on Python 3.10/3.11/3.12. Strict-mode ruff + mypy gating CI.
- Apache-2.0 license; bring-your-own-data pattern documented in
  [`LICENSE-DATA.md`](LICENSE-DATA.md).
- See [README](README.md) for the per-skill score table and phase inventory.

---

## Direction (v1.x)

### Coverage expansion

| Item | Likelihood |
|---|---|
| **Language-code coverage** — extend `lang_codes.py` beyond the current ~65 entries; the NLLB-200/Glot500 overlap languages (Tigrinya, Somali, Oromo, Kyrgyz, Tajik, Mongolian, etc.) are the prioritised next batch | Scheduled — tracked in archived change 0015 |
| **Glottolog subset bundling** — ship a date-locked Glottolog TSV snapshot alongside the SIL ISO 639-3 snapshot so `resolve_language()` can validate resource-class and endangerment tier offline | Likely if requested |
| **Expanded canonical-sources coverage** — add `canonical_sources.md` entries for under-represented language families (Niger-Congo branch extension was started in archived change 0012; further families depend on contributor demand) | Likely if requested |
| **Named-entity recognition skill** — a `linguistic-ner` specialist for low-resource NER pipeline decisions (annotation schema, projection from high-resource, evaluation pitfalls); CONTRIBUTING.md already frames the 19th-skill path | If requested |
| **Sign-language awareness** — extend `linguistic-speech` or add a slim Mindset stub covering sign-language corpus considerations (SignBank, ELAN tier conventions, handshape notation) | If requested |
| **ASR-pipeline coverage skill** — a `linguistic-asr` specialist for acoustic model decisions (wav2vec2 fine-tuning fertility, language-ID pre-filtering, G2P gap analysis); currently only partially addressed inside `linguistic-speech` | If requested |

### Quality and tooling

| Item | Status |
|---|---|
| **Promote `linguistic-speech` to 102/120** — speech is intentionally floored at 101; a dedicated improvement PR targeting D5 (canonical-sources MANDATORY READ injection) would lift it to the standard A− floor | Deferred — see `tests/e2e/scores.json` note field |
| **Expand skill-judge eval prompts for Mindset stubs** — `codeswitch`, `historical`, and `lexicon` currently hold B+ (96+) with 3-prompt evals; promoting to A− would require 5-prompt evals and score re-verification | Deferred from 0018 scope |
| **Per-language evaluation harness** — a lightweight fixture set exercising the orchestrator end-to-end for a small reference language (e.g., Yoruba) to complement the existing 349-test suite | Likely if requested |
| **`RELEASING.md` and release-engineering automation** — formal version-bump checklist, changelog tooling, and PyPI-adjacent packaging decisions; tracked as VOT-2110 (OSS-4b release engineering) | Forthcoming (separate ticket) |

### Community

- GitHub Discussions enabled with three categories: **Q&A**, **Languages**,
  **Show and tell** — see [CONTRIBUTING.md](CONTRIBUTING.md) for triage SLA
  (respond to issues and PRs within 5 business days).
- Linked sister repos: [`magic-data-agent-skills`](https://github.com/Votee-AI/magic-data-agent-skills)
  (Phase 2 data-pipeline sibling) and `cantopipe-demo` showcase.
- `CODE_OF_CONDUCT.md` and `.github/PULL_REQUEST_TEMPLATE.md` — listed as
  non-goals in 0018 but likely additions if the contributor base grows.

---

## Out of scope (here)

- **Phase 3 (Training Agent) and Phase 4 (Evaluation Agent)** of the MAGIC
  umbrella are separate sibling projects — this repo is the Phase 2 linguistic
  suite. See the MAGIC project for those roadmaps.
- **Closed-source extensions, hosted SaaS, or commercial features** — this repo
  ships open-source skill code only (Apache-2.0).
- **Per-language linguistics primers** — out of scope per 0018 non-goals; the
  suite captures *decision points*, not introductory textbook material.

---

## Cadence

- **v1.x patch / minor releases** driven by community input and reviewer
  findings — no fixed monthly cadence.
- **Major version bumps** when the `SKILL.md` schema, the OpenSpec spec-delta
  format, or the canonical-pipeline phase contract changes in a
  backwards-incompatible way.
- Release engineering details in `RELEASING.md` (forthcoming via VOT-2110).

---

## Influencing the roadmap

- File a **GitHub Discussion** under **Languages** if you want target-language
  coverage extended (e.g., a new `lang_codes.py` entry or a new
  `canonical_sources.md` family).
- File an **issue** with the `proposal` label for new skill ideas; include a
  one-paragraph use-case description so maintainers can gauge demand.
- Follow the **OpenSpec change workflow** for substantive contributions —
  see [CONTRIBUTING.md](CONTRIBUTING.md) Section 4. The next available change
  ID is `0019-...`.
