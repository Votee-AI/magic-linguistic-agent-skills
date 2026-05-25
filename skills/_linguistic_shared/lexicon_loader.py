"""Lexicon path resolution helper.

Resolves the path to a user-provided lexicon file via env-var precedence,
falling back to a tiny CC0 sample bundled with this repo. Implements the
Apache-2.0-code + bring-your-own-data pattern documented in LICENSE-DATA.md.

Env var precedence (highest to lowest):
  1. LEXICON_PATH (generic — set by user for the most common skill)
  2. JYUTPING_GLOSSARY_PATH (Jyutping-specific — set by linguistic-annotate users)
  3. Bundled CC0 sample at skills/<skill>/samples/sample.jsonl
  4. Empty path (caller decides whether to degrade or raise)

Why env vars and not config files: env vars work in CI / Docker / dev shells
without requiring a config-file convention this repo doesn't yet have. Future
work may add config-file precedence above env vars if needed.

Why fall back to a sample rather than raise: keeps skills functional in
demos, tests, and fresh clones. Skills SHOULD log a warning when falling
back so users notice the degraded mode.
"""

from __future__ import annotations

import os
import warnings
from pathlib import Path
from typing import Iterable

# Default precedence order. Skills can override by passing custom env_vars
# to resolve_lexicon_path() — e.g. linguistic-annotate may want
# JYUTPING_GLOSSARY_PATH to take precedence over the generic LEXICON_PATH.
DEFAULT_ENV_VARS: tuple[str, ...] = ("LEXICON_PATH", "JYUTPING_GLOSSARY_PATH")


class LexiconResolution:
    """Result of resolve_lexicon_path() — explicit so callers can log + branch."""

    __slots__ = ("path", "source", "is_sample")

    def __init__(self, path: Path, source: str, is_sample: bool) -> None:
        self.path = path
        self.source = source  # 'env:LEXICON_PATH', 'sample', etc.
        self.is_sample = is_sample

    def __repr__(self) -> str:
        return (
            f"LexiconResolution(path={str(self.path)!r}, source={self.source!r},"
            f" is_sample={self.is_sample})"
        )


def resolve_lexicon_path(
    sample_fallback: Path | str | None = None,
    env_vars: Iterable[str] = DEFAULT_ENV_VARS,
) -> LexiconResolution | None:
    """Resolve the lexicon path via env-var precedence with optional CC0 fallback.

    Args:
        sample_fallback: Path to the bundled CC0 sample for this skill. If None
            and no env var is set, returns None — caller decides what to do.
            Skills SHOULD provide their sample's path here so demos work out
            of the box.
        env_vars: Ordered iterable of env var names to check. Defaults to
            ("LEXICON_PATH", "JYUTPING_GLOSSARY_PATH"). The first env var
            with a non-empty value AND an existing file at that path wins.

    Returns:
        LexiconResolution describing which path was selected and whether
        it's the CC0 sample. Returns None ONLY if no env var matches AND
        no sample_fallback was provided.
    """
    for var in env_vars:
        raw = os.environ.get(var, "").strip()
        if not raw:
            continue
        path = Path(raw).expanduser()
        if path.is_file():
            return LexiconResolution(path=path, source=f"env:{var}", is_sample=False)
        # Env var set but file doesn't exist — be loud rather than silently fall through.
        warnings.warn(
            f"{var} is set to {raw!r} but the file does not exist; "
            f"continuing precedence chain",
            UserWarning,
            stacklevel=2,
        )

    if sample_fallback is None:
        return None
    sample_path = Path(sample_fallback).expanduser()
    if not sample_path.is_file():
        return None
    return LexiconResolution(path=sample_path, source="sample", is_sample=True)


def lexicon_path_for_skill(
    skill_dir: Path | str,
    **kwargs,
) -> LexiconResolution | None:
    """Convenience wrapper: resolve a skill's lexicon with its samples/sample.jsonl as fallback.

    Args:
        skill_dir: Path to the skill's root directory (e.g. skills/linguistic-lexicon).
        **kwargs: Forwarded to resolve_lexicon_path() (env_vars override).

    Returns:
        Same as resolve_lexicon_path().
    """
    sample = Path(skill_dir).expanduser() / "samples" / "sample.jsonl"
    return resolve_lexicon_path(sample_fallback=sample, **kwargs)
