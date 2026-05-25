# Changelog

All notable changes to `magic-linguistic-agent-skills` follow [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- (entries land here between releases)

## [1.0.0] — 2026-MM-DD (target: OSS launch)

### Added

**Skills shipped** (18 total)
- linguistic-orchestrator (entry point, A− 102)
- linguistic-scope, scripts, tokenize, ethics (Phase 1 Scope, all A− 102-106)
- linguistic-corpus, bitext, transfer (Phase 2 Acquire, all A− 102-105)
- linguistic-morph, syntax, annotate, semantics, discourse, speech (Phase 3 Analyze, A− 101-103)
- linguistic-eval (Phase 4 Evaluate, A− 104)
- linguistic-codeswitch, historical, lexicon (Optional Mindset, B+ 97-98)

**Infrastructure**
- 349/349 regression tests passing
- Strict-mode ruff + mypy CI gates
- Python 3.10+ compatibility (3.10/3.11/3.12 tested)
- Apache-2.0 licensed; data-licensing boundary documented in LICENSE-DATA.md (VOT-2107)

**Documentation**
- Marketing-first README with phase-grouped skill catalog + Mermaid pipeline diagram (VOT-2100)
- docs/INSTALL.md, ENV_VARS.md, SYSREQS.md + 3 per-language quickstarts (Cantonese, Yoruba, Khmer) (VOT-2117)
- ROADMAP.md, CONTRIBUTING.md, .github/CODEOWNERS, .github/SUPPORT.md, .github/DISCUSSION_TEMPLATE/ (VOT-2113)
- LICENSE, NOTICE, TRADEMARK.md, CLA/DCO posture (VOT-2106)

**Compliance**
- IP sweep clean (zero P0 findings) (VOT-2102)
- 13 Python dependencies audited; zero CC-BY-NC / GPL / SSPL / BUSL hits (VOT-2104)
- Zero outbound network calls by default; PRIVACY.md documents posture (VOT-2115)

### Notes
- See `RELEASING.md` for the semver / release-cadence policy
- See `LICENSE-DATA.md` for the code-vs-data licensing boundary (bring-your-own-data pattern for production lexicons)

[Unreleased]: https://github.com/Votee-AI/magic-linguistic-agent-skills/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/Votee-AI/magic-linguistic-agent-skills/releases/tag/v1.0.0
