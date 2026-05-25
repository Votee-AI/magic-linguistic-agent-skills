# skill-judge Dashboard — `linguistic-agent-skills`

> **Snapshot:** 2026-04-23
> **Methodology:** Live skill-judge evaluation per skill against the [softaworks/agent-toolkit/skills/skill-judge](https://github.com/softaworks/agent-toolkit/tree/main/skills/skill-judge) 8-dimension 120-pt rubric. Scores produced by parallel subagents (Waves 1-4) and main-loop Sonnet (Wave 5 after rate-limit), each reading the target skill's SKILL.md + references + scripts + evals.json and applying the rubric with line-range / quoted-evidence justifications.
> **Machine-readable source of truth:** [`tests/e2e/scores.json`](../tests/e2e/scores.json)
> **Per-skill detail:** [`tests/e2e/skill-judge-reports/<skill>-iter2-live.md`](../tests/e2e/skill-judge-reports/)

---

## Score table (all 18 skills, ranked by live score)

| Skill | Phase | Pattern | Live | Grade | Δ vs Sim | Δ vs Target | Floors |
|---|---|---|---|---|---|---|---|
| linguistic-ethics | 1 | Process | **106** | A− | −4 | +4 | ✅ |
| linguistic-scope | 1 | Process | **105** | A− | +1 | +3 | ✅ |
| linguistic-transfer | 2 | Process | **105** | A− | −1 | +9 | ✅ |
| linguistic-eval | 4 | Tool | **104** | A− | −4 | +2 | ✅ |
| linguistic-tokenize | 1 | Tool | **104** | A− | 0 (exact) | +8 | ✅ |
| linguistic-scripts | 1 | Tool | **104** | A− | 0 (exact) | +8 | ✅ |
| linguistic-corpus | 2 | Tool | **103** | A− | +1 | +7 | ✅ |
| linguistic-annotate | 3a | Process | **103** | A− | −2 | +7 | ✅ |
| linguistic-bitext | 2 | Process | **102** | A− | +1 | +6 | ✅ |
| linguistic-morph | 3a | Tool | **102** | A− | −1 | +6 | ✅ |
| linguistic-syntax | 3a | Process | **102** | A− | +1 | +6 | ✅ |
| linguistic-semantics | 3b | Process | **102** | A− | +1 | +6 | ✅ |
| linguistic-discourse | 3b | Philosophy | **102** | A− | −1 | +6 | ✅ |
| linguistic-orchestrator | 0 | Process | **102** | A− | (was PENDING) | 0 | ⚠️ D5 fixed post-eval |
| linguistic-speech | 3b | Tool | **101** | A− | −3 | +5 | ✅ |
| linguistic-lexicon | 4 (opt) | Mindset | **98** | B+ | 0 (exact) | +2 | ✅ |
| linguistic-codeswitch | 4 (opt) | Mindset | **97** | B+ | 0 (exact) | +1 | ✅ |
| linguistic-historical | 4 (opt) | Mindset | **97** | B+ | 0 (exact) | +1 | ✅ |

**Targets:** entry-point + ethics + eval skills target A− (≥ 102/120); other specialists target B+ (≥ 96/120). Optional Mindset stubs target B+ with relaxed per-dim floors (D1≥13 vs ≥15; D5≥10 vs ≥12).

**Per-dimension floors** (must clear for any skill to ship):

| Dim | Standard | Mindset (relaxed) |
|---|---|---|
| D1 Knowledge Delta | ≥ 15/20 | ≥ 13/20 |
| D3 Anti-Pattern Quality | ≥ 10/15 | ≥ 10/15 |
| D4 Spec/Description | ≥ 13/15 | ≥ 13/15 |
| D5 Progressive Disclosure | ≥ 12/15 | ≥ 10/15 |

---

## Live-vs-simulated calibration pattern

The session ran two scoring passes per skill: an initial **simulated** score (main-loop Sonnet applying the rubric heuristically while authoring) and a **live** score (independent re-evaluation against the actual SKILL.md content + script outputs + eval assertions).

| Calibration band | Skills | Why |
|---|---|---|
| Within ±1 (honest) | scripts, tokenize, corpus, bitext, morph, syntax, semantics, discourse, scope, transfer, codeswitch, historical, lexicon | Structural Tool/Mindset content (tables, recipes, named methods, numerical thresholds) simulates accurately. |
| Over-credited by 2-4 pts | ethics (110→106), eval (108→104), annotate (105→103), speech (104→101) | Interpretive Process/A-tier content saturated D1=18 in simulation but the live rubric pushes it back to 17 unless every claim has *both* numerical anchor *and* named comparator. |

**Suite-wide pattern surfaced by live scoring:** `canonical_sources.md` is unreachable from SKILL.md across most skills (no MANDATORY READ injection). This consistently knocks D5 by 1 pt vs simulation. A 1-line "## Refresh / canonical sources → see `references/canonical_sources.md`" addition per skill would lift the cluster by ~1 pt each.

---

## Real defects caught by live evaluation (all fixed)

| Severity | Skill | Bug | Fix |
|---|---|---|---|
| P1 | scope | `lang_codes.py` Quechua subtag records (quz/quy/quh) missing `macrolang='que'`; `is_macrolanguage('Quechua')` returned False; the structured stop-gate (exit code 3) silently failed for Quechua/Pashto/Sami despite being in the SKILL.md trigger list. | Added subtag entries with `macrolang="que"`; gate now fires correctly. |
| P1 | speech | `ipa_validate.py` Yoruba inventory mixed orthographic Latin (`á à ā é è ē í ì ī ó ò ō ú ù ū`) with IPA (`ɔ ɛ ŋ ɲ ɡ ṣ`) and omitted bare `o` / `ọ`. The flagship eval-#3 minimal-pair `"ọkọ̀"` returned `valid:false`. Validation loop also double-counted combining grave U+0300 (in tone_marks AND invalid_characters). | Rebuilt inventory to include both IPA + orthographic forms + base oral vowels; validation loop now skips combining tone marks. `"ọkọ̀"` validates correctly. |
| P1 | orchestrator | SKILL.md never injected MANDATORY READ pointers at the references; D5 floor failed (11 vs 12). | Added explicit MANDATORY READ block at decision points (phase entry/transition for `pipeline_phases.md`; triage/disambiguation for `routing_logic.md`) with "do NOT load both for status updates" guard. |

---

## How to read a per-skill report

Each skill has a per-iteration report at `tests/e2e/skill-judge-reports/<skill>-iter<N>-live.md`. Structure:

- **Total + grade + verdict** (SHIP / SHIP_AS_IS / SHIP_WITH_BUG_FIX / ITERATE).
- **Per-dim score table** with one-sentence justifications + line-range citations.
- **E:A:R ratio** (Expert : Activation : Redundant content per skill-judge methodology).
- **Eval verification** — picked 1-2 prompts from `evals/evals.json`, simulated with-skill vs baseline, scored against `assertions`.
- **Known defects** (P1/P2/P3) — concrete bugs surfaced.
- **Top-3 improvements** — projected score uplift per fix.

---

## Summary by phase

| Phase | OpenSpec change | Skills | Avg live score | Status |
|---|---|---|---|---|
| 0 (Bootstrap) | 0001-bootstrap-linguistic-skills | orchestrator | 102 | implemented + bug-fixed |
| 1 (Foundational) | 0002-foundational-modules | scope, scripts, tokenize, ethics | 104.75 | implemented |
| 2 (Data Acquisition) | 0003-data-acquisition-modules | corpus, bitext, transfer | 103.3 | implemented |
| 3a (Linguistic Structure) | 0004a-linguistic-structure-modules | morph, syntax, annotate | 102.3 | implemented |
| 3b (Linguistic Meaning) | 0004b-linguistic-meaning-modules | semantics, discourse, speech | 101.7 | implemented + speech bug-fixed |
| 4 (Evaluation + Optional) | 0005-evaluation-and-optional-modules | eval, codeswitch, historical, lexicon | 99 (eval 104; Mindset avg 97.3) | implemented |

---

## Reproducing the scores

### Live skill-judge re-evaluation (per skill)

```
# In Claude Code, with the skill-judge skill installed:
/skill-judge skills/linguistic-<name>/

# Or via subagent:
Agent({
  description: "Live eval: linguistic-<name>",
  subagent_type: "general-purpose",
  prompt: "<see template in tests/e2e/skill-judge-reports/<skill>-iter2-live.md>"
})
```

### Knowledge-delta verification (per eval prompt)

Each `skills/<skill>/evals/evals.json` defines 3-5 prompts with `assertions` (must_contain / must_contain_one / must_not_contain / max_length_words). For each prompt, run two subagent responses:
- **with-skill**: the agent has read SKILL.md + relevant references + scripts.
- **baseline**: same model + prompt without skill context.

Score by counting passed assertions per condition; flag knowledge-delta as HIGH (≥ 10 point gap), MEDIUM (5-10), LOW (< 5).

### Updating scores.json

When re-running, replace the existing iter-N entry per the schema:

```json
{
  "linguistic-<name>": {
    "iter-N": {
      "total": <int>,
      "dims": {"D1": ..., "D2": ..., ..., "D8": ...},
      "grade": "A | A- | B+ | B | C | D | F",
      "target_grade": "A- | B+",
      "target_score": <int>,
      "delta_vs_target": <int>,
      "per_dim_floors_met": <bool>,
      "method": "live-skill-judge | live-subagent | simulated",
      "knowledge_delta": "HIGH | MEDIUM | LOW",
      "evals_verified": [<int>, <int>],
      "verdict": "SHIP | SHIP_AS_IS | SHIP_WITH_BUG_FIX | ITERATE | REJECT",
      "note": "...",
      "timestamp": "YYYY-MM-DD",
      "report": "tests/e2e/skill-judge-reports/<skill>-iter<N>-live.md",
      "replaces": "iter-<N-1>"
    }
  }
}
```

---

## Open improvement themes (project ~+1-3 pts per skill if applied)

1. **Add MANDATORY READ for `canonical_sources.md`** (suite-wide D5 +1 opportunity — applies to: bitext, corpus, morph, syntax, annotate, semantics, transfer, eval, speech).
2. **Add inline worked end-to-end examples** in skills that lean tabular (scope, semantics, syntax, morph, annotate) — D1+1 / D8+1.
3. **Wire `--measure` modes** in scripts currently stubbed at Phase-2 (most Tool-pattern skills).
4. **Anchor numeric / behavioral claims with both a number AND a named comparator** in Process/A-tier skills (ethics, eval, transfer) to cleanly hit D1=18+.

---

## Provenance + audit

- Live-eval session: 2026-04-23.
- Subagent IDs (per Wave) preserved in `tests/e2e/scores.json` `evaluator` field where applicable.
- All commits traceable via `git log` from `v0.1.0` tag forward.
- CI (GitHub Actions) re-runs frontmatter / structural / regression tests on every push; protects the 18 shipped skills against drift.
