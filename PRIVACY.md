# Privacy

This document declares what `magic-linguistic-agent-skills` does and does not send over the network.

## Summary (TL;DR)

This skill suite ships as markdown prompt templates and local Python scripts; it sends **zero telemetry, zero usage data, and zero phone-home pings**. No outbound network traffic occurs unless the consumer explicitly invokes a skill that requires an external dependency (such as downloading a tokenizer vocabulary from Hugging Face Hub).

## What we audit

The repo was audited on 2026-05-22 (commit `404a46a5a15b92a7cee833a9862ac95b42a478ad`) for:

- Telemetry / analytics SDKs in `requirements.txt` (PostHog, Sentry, Datadog, Mixpanel, Amplitude, Segment, Rollbar, Bugsnag, Honeycomb, OpenTelemetry)
- Telemetry SDK `import` / `from` statements in all 32 Python source files under `skills/`
- Outbound HTTP call patterns (`requests`, `urllib`, `httpx`, `aiohttp`, `http.client`, `urlopen`)
- Telemetry-flavored keywords (`telemetry`, `analytics`, `phone_home`, `usage_report`, `feature_flag`, `opt-out` / `opt-in`)
- Hugging Face Hub upload calls in `linguistic-tokenize` and elsewhere (`push_to_hub`, `upload_folder`, `upload_file`, `create_repo`, `HfApi()`)
- Subprocess-invoked networking (`curl`, `wget`, `ping`) via `subprocess`

## Findings

| Check | Result |
|---|---|
| Telemetry SDK packages in `requirements.txt` | **None.** Only `pytest`, `pyyaml`, `ruff`, `mypy`, `types-PyYAML`. |
| Telemetry SDK imports in source | **Zero hits** across all 32 Python files. |
| Outbound HTTP call patterns in source | **Zero hits.** No `requests`, `httpx`, `aiohttp`, or `urllib` usage anywhere. |
| Telemetry keywords | Two benign hits in test infrastructure (`NO_NETWORK=1` opt-in guard in `conftest.py`; `opt-out` in a comment in a changelog test). Neither is production phone-home code. |
| `linguistic-tokenize` HF Hub uploads | **None.** All three scripts (`fertility_audit.py`, `sample_segmenter.py`, `vocab_coverage.py`) operate entirely from in-memory cached lookup tables. No `transformers`, `huggingface_hub`, or `tiktoken` imports in production paths — `tiktoken` is an optional runtime dep in `sample_segmenter.py` with a graceful ImportError fallback. |
| HF Hub uploads suite-wide | **None.** No `push_to_hub`, `upload_folder`, `upload_file`, `create_repo`, or `HfApi()` calls anywhere. |
| Subprocess networking | **None.** No subprocess calls invoking `curl`, `wget`, or `ping`. |
| `from transformers import AutoTokenizer` | Found in one **markdown reference doc** (`skills/linguistic-tokenize/references/byte_fallback.md`) as a code snippet example. This is documentation, not executable production code. |

## What the suite DOES send over the network (only when the consumer triggers it)

These are on-demand, consumer-initiated calls only. There is no automatic or background traffic.

- **`linguistic-tokenize` skill** — if a consumer runs `sample_segmenter.py` and `tiktoken` is not yet cached locally, `tiktoken` may download its encoding files from OpenAI's CDN on first use. This is standard `tiktoken.get_encoding()` behavior and is fully controlled by the consumer's environment. No text or corpus samples are uploaded. To run fully offline, pre-cache the encoding or set `TIKTOKEN_CACHE_DIR` to a pre-populated local path.

- **None of the other skills** make outbound network calls during their core function. All scripts operate on bundled local data tables (cached fertility baselines, script recommendation tables, language lookup tables).

## What the suite does NOT send

- No telemetry to any third party
- No usage statistics, error reports, or feature-flag sync
- No metrics endpoint pings
- No "I'm alive" beacons
- No automatic update checks
- No corpus or sample data uploads to any service
- No PII (no email collection, no machine fingerprinting)
- No HF Hub uploads of any kind

## Disable network-dependent behavior

The suite never assumes network availability. To make this explicit for `linguistic-tokenize`:

```bash
export TIKTOKEN_CACHE_DIR=/path/to/prepopulated/cache  # use pre-cached tiktoken encodings
```

If `sample_segmenter.py` is invoked without `tiktoken` installed, it logs a structured JSON error with install instructions and exits gracefully (exit code 2) — it does not attempt any network fallback.

## Future telemetry policy

If telemetry is ever added to this suite:

- **MUST be opt-in by default** (`MAGIC_TELEMETRY=1` to enable, not an env var to disable)
- **MUST be documented here** in `PRIVACY.md` with: what is sent, where it goes, and retention period
- **MUST be disablable by a single env var** clearly named (e.g. `MAGIC_TELEMETRY=0`)
- **MUST NOT collect PII** without explicit user consent

## How to report a privacy concern

If you observe any network traffic from this suite that contradicts this document, please open an issue. The audit methodology and grep patterns are documented in the [VOT-2115 Linear ticket](https://linear.app/votee/issue/VOT-2115) and reproduced in the Step 1-3 commands in `openspec/changes/oss-7b-telemetry-audit/` (once that change set is applied).

## Audit metadata

| Field | Value |
|---|---|
| Audit date | 2026-05-22 |
| Audit branch | `feature/vot-2115-oss-7b-telemetry` (off `dev`) |
| Audited commit | `404a46a5a15b92a7cee833a9862ac95b42a478ad` |
| Python files audited | 32 (all files under `skills/`) |
| Linear | VOT-2115 (sub of VOT-2098) |
| Auditor | automated executor agent (single worker; expected no-op confirmed) |
