# Install

`magic-linguistic-agent-skills` is a Claude Code Skills suite — markdown `SKILL.md` files plus supporting Python scripts. It works with any consumer that loads Claude Code-format skills.

## Install matrix

| Consumer | Command | Notes |
|---|---|---|
| **Claude Code** | `ln -s "$(pwd)/skills" ~/.claude/skills/linguistic` | Symlink the skills dir; Claude Code picks them up on next session |
| **Cursor** | Follow Cursor's skill registry instructions; point at this repo's `skills/` directory | No standard CLI command; consult Cursor docs for your version |
| **Google ADK direct import** | `from skills._linguistic_shared.lexicon_loader import resolve_lexicon_path` | Skills' scripts are importable Python modules; `SKILL.md` files are read by ADK adapters |
| **Raw Python (programmatic)** | Clone repo → `pip install -r requirements.txt` → import individual skill scripts | Useful for CI / batch processing; bypasses the Claude Code skill-registration layer |

## Quick install (Claude Code)

```bash
git clone https://github.com/Votee-AI/magic-linguistic-agent-skills.git
cd magic-linguistic-agent-skills
pip install -r requirements.txt
ln -s "$(pwd)/skills" ~/.claude/skills/linguistic
# Restart Claude Code to pick up the new skills
```

## Verify install

```bash
# Should list 18 linguistic-* skill directories
ls skills/linguistic-*

# Should import without error
python3 -c "
import sys
sys.path.insert(0, 'skills/_linguistic_shared')
from lexicon_loader import resolve_lexicon_path
print('OK')
"
```

If the `lexicon_loader` import fails, you may be on a checkout predating VOT-2107 PR #4. Pull the latest `dev` or `main`.

## Upgrade

```bash
cd /path/to/magic-linguistic-agent-skills
git pull
pip install -r requirements.txt --upgrade
# No need to re-symlink; the symlink continues to point at the same skills/ dir
```

## Uninstall

```bash
rm ~/.claude/skills/linguistic  # removes the symlink only; repo and local cache are untouched
```

## See also

- `docs/ENV_VARS.md` — env var configuration reference
- `docs/SYSREQS.md` — Python / memory / OS / platform requirements
- `docs/quickstart-cantonese.md`, `docs/quickstart-yoruba.md`, `docs/quickstart-khmer.md` — per-language worked examples
- `LICENSE-DATA.md` — code vs data licensing (bring-your-own production data via env vars)
