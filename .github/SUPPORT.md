# Support

## Where to get help

| Question type | Best channel | Response expectation |
|---|---|---|
| Installation / usage / debugging | [GitHub Discussions — Q&A](https://github.com/Votee-AI/magic-linguistic-agent-skills/discussions/categories/q-a) | First-touch response within 5 business days (see CONTRIBUTING.md triage SLA) |
| New target-language coverage requests | [GitHub Discussions — Languages](https://github.com/Votee-AI/magic-linguistic-agent-skills/discussions/categories/languages) | Acknowledged within 5 business days; scoped via OpenSpec change if accepted |
| Reproducible bug reports | [GitHub Issues](https://github.com/Votee-AI/magic-linguistic-agent-skills/issues/new/choose) | Acknowledged + triaged within 5 business days |
| Feature proposals (new skills, capability extensions) | GitHub Issues with the `proposal` label | Discussed before any implementation work; OpenSpec workflow applies (see CONTRIBUTING.md §4) |
| Security disclosures | See [SECURITY.md](../SECURITY.md) — do NOT file in public issues | Per SECURITY.md SLA |
| Research collaboration / commercial inquiries | Email the maintainer (contact via GitHub profile) | Best-effort, no SLA |

## Not supported

- Real-time chat (no Discord / Slack / IRC channel — keeps the bus factor visible; everything happens in GitHub so newcomers can search history)
- Custom skill development on demand (file a proposal Issue, but implementation timing depends on maintainer bandwidth)
- Skills for languages where no public reference corpus / dictionary exists (we cannot bootstrap from nothing — the prerequisite for adding a new target language is at least one open data source)

## Documentation pointers

- [README](../README.md) — overview, install, per-skill score table
- [CONTRIBUTING.md](../CONTRIBUTING.md) — dev setup, OpenSpec workflow, lint conventions, skill-judge rubric (10 sections)
- [LICENSE-DATA.md](../LICENSE-DATA.md) — code vs data licensing boundary; bring-your-own-data pattern (VOT-2107)
- [THIRD_PARTY_LICENSES.md](../THIRD_PARTY_LICENSES.md) — Python dependency licenses (VOT-2104)
- [PRIVACY.md](../PRIVACY.md) — telemetry posture (VOT-2115)
- [ROADMAP.md](../ROADMAP.md) — forward-looking direction (VOT-2113, this PR — drafted by worker-A in parallel)
