# System requirements

## Python

| | |
|---|---|
| **Minimum** | 3.10 (`python_version = "3.10"` in `pyproject.toml`) |
| **Tested** | 3.10, 3.11, 3.12 (CI matrix in `.github/workflows/tests.yml`) |
| **PyPy** | Not tested. The suite uses no C extensions, so it should work, but is unverified. |

## OS / platform

| Platform | Status | Notes |
|---|---|---|
| macOS (Apple Silicon + Intel) | Primary dev platform | All contributors run macOS; all skills developed and validated here |
| Linux (Ubuntu 22.04+, Debian 12+) | CI platform | GitHub Actions ubuntu-latest; expected to work on any mainstream distribution |
| Windows (native) | Untested | Path-handling differences are unverified. WSL2 is the recommended path on Windows. |
| Windows (WSL2) | Should work | Effectively Linux; no known blockers |

## Memory and disk

| Resource | Required | Notes |
|---|---|---|
| Memory | 256 MB headroom | The suite itself is lightweight; memory usage is dominated by whatever LLM or tokenizer you load alongside it |
| Disk (repo) | ~30 MB | Skills, tests, and docs |
| Disk (bundled data) | ~183 KB | `skills/_linguistic_shared/data/iso_639_3_snapshot.tsv` (~180 KB, SIL permissive) + `skills/linguistic-lexicon/samples/sample.jsonl` (~3 KB, CC0) |
| Network | Zero outbound | No phone-home or telemetry. See `PRIVACY.md`. `git pull` for upgrades; HuggingFace tokenizer downloads only if you invoke `linguistic-tokenize` with a non-cached model. |
| GPU | Not required | The suite makes decisions about training and evaluation but does not run training itself |

## Required Python dependencies

From `requirements.txt`:

| Package | Pin | Why |
|---|---|---|
| `pytest` | `>=7.0` | Test framework |
| `pyyaml` | `>=6.0` | SKILL.md frontmatter parsing |
| `ruff` | `>=0.4,<0.5` | Linter (strict mode enforced in CI) |
| `mypy` | `>=1.10,<2.0` | Type checker (strict mode enforced in CI) |
| `types-PyYAML` | `>=6.0,<7.0` | Mypy stubs for pyyaml |

All five dependencies pass the license-compatibility gate. See `THIRD_PARTY_LICENSES.md` (VOT-2104 / PR #2) for full license details.

## Optional dependencies

Some skills consult external tools or data when present, but degrade gracefully when absent:

| Optional | When you need it | Install |
|---|---|---|
| `transformers` + `tokenizers` (HuggingFace) | If you want `linguistic-tokenize` to compute actual fertility scores (vs. returning routing recommendations only) | `pip install transformers tokenizers` |
| `google-adk` + `google-genai` + `litellm` | If you want to run skills via ADK's `LlmAgent` abstraction | `pip install google-adk google-genai litellm` |
| User-provided lexicon (e.g. words.hk `glossary_v9.jsonl`) | If you want `linguistic-lexicon` to use a real ~55 K-entry dictionary instead of the 20-entry CC0 sample | Download per upstream terms; set `LEXICON_PATH` or `JYUTPING_GLOSSARY_PATH`. See `docs/ENV_VARS.md`. |
| `pip-licenses` | If you want to re-run the dependency license audit locally | `pip install pip-licenses` |

## Cost estimates

The suite itself runs locally and costs nothing — there are no LLM API calls inside `import skills.linguistic_*`.

When you use these skills inside an agent (Claude Code, Cursor, ADK), cost is whatever your LLM provider charges. A representative orchestrator session that routes through 3–4 skills typically consumes 2–5 K input tokens and produces 200–500 output tokens.

| Context | Approximate cost per orchestrator session |
|---|---|
| Pure Python invocation (no LLM) | $0.00 |
| ADK with a cheap model (claude-haiku, gpt-4o-mini) | $0.001–$0.005 |
| ADK with a mid-tier model (claude-sonnet) | $0.01–$0.03 |
| ADK with a premium model (claude-opus, gpt-4) | $0.05–$0.15 |

These figures are LLM costs only. The suite contributes no additional cost.

Rates above are approximate as of 2026-05. Check your provider's current pricing page before budgeting.

## See also

- `docs/INSTALL.md` — install matrix
- `docs/ENV_VARS.md` — env var configuration
- `THIRD_PARTY_LICENSES.md` — dependency licenses (VOT-2104)
- `PRIVACY.md` — telemetry / network posture (VOT-2115)
