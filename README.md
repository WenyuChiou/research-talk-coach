<div align="center">

# Research Talk Coach

**Give your agent a paper. Get audience-ready slides and a full speaking script.**

[English](README.md) · [繁體中文](README.zh-TW.md) · [Examples](examples/quickstart.md) · [Testing](docs/testing.md) · Part of [ai-research-skills](https://github.com/WenyuChiou/ai-research-skills)

[![Version: v1.0.0](https://img.shields.io/badge/version-v1.0.0-blue.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Package checks](https://github.com/WenyuChiou/research-talk-coach/actions/workflows/test.yml/badge.svg)](https://github.com/WenyuChiou/research-talk-coach/actions/workflows/test.yml)

</div>

A portable agent skill that turns a research paper into a talk understandable outside your specialty—handling evidence selection, prerequisite ordering, figure explanations, full speaking scripts, and optional rehearsal review.

![Workflow: share a paper, receive slides and a full script, optionally rehearse and refine](docs/assets/workflow.png)

## Modes

| Mode | Trigger | Output |
|---|---|---|
| **Produce** | Paper + audience + time | Complete deck (PPTX when supported), speaker-note & standalone scripts, timing, Q&A |
| **Plan** | Explicit planning-only request | Audience brief, claim/evidence map, prerequisite map, timed storyline |
| **Edit** | Slide, figure, note, or script request | Scoped revisions, first-use term cues, spoken read-through wording, evidence limits |
| **Review** | Rehearsal recording, transcript, or Q&A | Evidence-labeled diagnosis, concrete explanation fixes, practice tasks |

## Quick Install

Install **only** the self-contained [`skills/research-talk-coach`](skills/research-talk-coach/SKILL.md) directory (keep `references/` with it).

- **Codex:** Ask Codex: `Install the skill from https://github.com/WenyuChiou/research-talk-coach/tree/main/skills/research-talk-coach`, then invoke `$research-talk-coach`.
- **Via [ai-research-skills](https://github.com/WenyuChiou/ai-research-skills):** Deploy with companions using `bash scripts/deploy.sh --with-companions` or `.\scripts\deploy.ps1 -WithCompanions`.
- **Claude Code / Codex / Gemini / Antigravity / Cursor:** Clone and copy `skills/research-talk-coach/` to your host's skill directory:

```bash
git clone https://github.com/WenyuChiou/research-talk-coach.git
# Copy skills/research-talk-coach/ into:
#   Claude Code:  ~/.claude/skills/research-talk-coach/      (invoke /research-talk-coach)
#   Codex:        ~/.codex/skills/research-talk-coach/       (invoke $research-talk-coach)
#   Gemini:       ~/.gemini/skills/research-talk-coach/
#   Antigravity:  ~/.agents/skills/research-talk-coach/
#   Cursor:       ~/.cursor/skills/research-talk-coach/
```

Compare versions before overwriting any local customizations.

## Copy-Paste Prompts

**1. Paper to full deck and script**
```text
Use $research-talk-coach to build a 12-minute English presentation from this paper (Q&A excluded) for researchers outside this specialty. Deliver the PPTX with the full script in speaker notes, a separate readable script, timing, and likely Q&A.
```

**2. Fix a slide, figure, or script explanation**
```text
Use $research-talk-coach. Explain the method's role before its name on slide 4, clarify any unexplained terms or numbering gaps across text and figures, and read through the revised spoken script for flow.
```

**3. Coach from a rehearsal or transcript**
```text
Use $research-talk-coach. Compare this rehearsal recording (or transcript) with my prepared slides and script. Flag where an unfamiliar listener could lose the thread, revise the wording, check timing, and separate observation from inference.
```

## Core Guardrails

- **Explain before naming:** Introduce what a method or term does in plain language on first use—across slides, figure labels, and speech—before technical jargon or codes.
- **Match evidence strictly:** Preserve uncertainty, estimators, and scope; non-significance is not equivalence, similar averages are not equal distributions, and diagrams do not prove causality.
- **Full spoken read-through:** Drafted scripts are checked sentence by sentence for natural spoken flow and cold-listener clarity, never delivered as dense report prose.
- **Capability & verification honesty:** File rendering and audio analysis depend on host tools; missing capabilities are disclosed, and offline checks do not prove human comprehension ([Testing & limits](docs/testing.md)).
- **Companion skills:** Progressive talk/architecture diagrams live in [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer); manuscript prose and evidence alignment live in [`academic-writing-skills`](https://github.com/WenyuChiou/academic-writing-skills) (via [`ai-research-skills`](https://github.com/WenyuChiou/ai-research-skills)).

[MIT](LICENSE) · [Visual asset notes](docs/assets/prompts.md) · [More examples](examples/quickstart.md)
