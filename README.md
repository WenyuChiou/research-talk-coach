<div align="center">

![Research Talk Coach — from paper to presentation](docs/assets/social-preview.jpg)

# Research Talk Coach

**Give your agent a paper. Get slides and a full speaking script.**

[English](README.md) · [繁體中文](README.zh-TW.md) · [Examples](examples/quickstart.md) · [Testing](docs/testing.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Package checks](https://github.com/WenyuChiou/research-talk-coach/actions/workflows/test.yml/badge.svg)](https://github.com/WenyuChiou/research-talk-coach/actions/workflows/test.yml)

</div>

A portable agent skill for turning a research paper into a talk that makes sense
to its audience, especially researchers outside your specialty. It guides
evidence selection, explanation, slides, full scripts, and optional rehearsal
feedback. It is not just an outline generator or an English polishing prompt.

## Start with your paper

```text
Use $research-talk-coach to make a presentation from this paper,
with a complete speaking script. I have 18 minutes, excluding Q&A.
The audience is researchers outside this specialty. Use English.
Create the PPTX, put the full script in speaker notes, and provide
a separate readable script. Keep the scientific figures accurate.
```

You do not need to write the outline, make an initial deck, or record yourself
first. Supply the paper, audience, available time, and any required language or
template. The agent should handle the rest, asking only about consequential gaps.
If you want planning first, say so explicitly.

![Workflow: share a paper, receive slides and a full script, optionally rehearse and refine](docs/assets/workflow.png)

## What you get

| Deliverable | What it includes |
|---|---|
| Presentation | Audience-appropriate sequence, readable scientific figures, clear comparisons and evidence-supported takeaways |
| Full speaking script | Complete sentences in slide notes and a separate slide-numbered copy, with transitions and reading cues |
| Timing and preparation | Estimated section times, room for pauses, relevant backup material and Q&A |
| Optional rehearsal revision | Recording or transcript compared with the prepared talk, with concrete changes and practice tasks |

**File and audio capabilities come from the host agent.** The skill provides
instructions, not a PowerPoint renderer or speech-recognition engine. Producing
and checking a PPTX requires suitable file tools. Direct voice analysis requires
audio support. If a capability is unavailable, the agent must state what remains
unfinished, rather than call an outline a finished deck or a transcript listening.

## Install

The installable directory is
[`skills/research-talk-coach`](skills/research-talk-coach/SKILL.md).
Keep its `references/` directory with it. No API key or Python package is required
to load the instructions. Using your agent's models or tools may have costs.

### Codex

Ask Codex to install this GitHub skill directory:

```text
Install the skill from
https://github.com/WenyuChiou/research-talk-coach/tree/main/skills/research-talk-coach
```

Then invoke `$research-talk-coach` in a subsequent turn. If an older or personal
copy already exists, compare versions before replacing it. Do not overwrite
local preferences blindly.

### Claude Code or manual installation

Clone the repository:

```bash
git clone https://github.com/WenyuChiou/research-talk-coach.git
```

Copy **only** `skills/research-talk-coach/` into your host's skill directory:

| Host | Destination |
|---|---|
| Codex bundled skill installer | `$CODEX_HOME/skills/research-talk-coach/`, normally `~/.codex/skills/research-talk-coach/` |
| Claude Code personal skill | `~/.claude/skills/research-talk-coach/` |
| Other agent | Use its documented skill loader, or ask it to read `SKILL.md` and the linked references |

For Claude Code, invoke `/research-talk-coach` after loading the skill. See the
[official Claude Code skill guide](https://code.claude.com/docs/en/skills).
Do not copy the repository root into the loader as though it were the skill
folder. Review an existing destination before replacing anything.

This is a standalone skill package, not a marketplace registration. Host-specific
installation behavior and tool availability vary. We do not claim end-to-end
compatibility testing across every agent.

## After your first rehearsal

```text
Use $research-talk-coach. Here is my rehearsal recording (or transcript).
Compare it with the slides and script you prepared. Identify where an
unfamiliar listener could lose the thread, revise those explanations,
and check the timing. Separate observed evidence from inference.
```

Either a recording or transcript is enough to start. A transcript supports
content and Q&A analysis, but not claims about pronunciation, tone, or nervousness.
Do not upload private recordings to a new service without authorization.

## What changes in the talk

- Explain what a method helps you learn **before** listing its name and steps.
- Select findings by meaning and evidence, not just statistical significance.
- Speak concept names, and remind listeners of important definitions when reused.
- Give each slide one main understanding task, not an arbitrary one-word limit.
- Explain what a chart compares, what it shows, and why it matters.
- Answer the question asked. A request for an example needs an example, not more jargon.

Simplification must preserve uncertainty. A non-significant difference is not
proof of equality. Similar averages do not establish similar distributions.
A diagram alone does not establish causality.

## Check whether it helped

The agent checks source consistency, notes, timing arithmetic and rendered slides
when supported. You can then ask an unfamiliar listener to restate the research
question, comparison, main finding and limit, without prompting the answers.

These are separate checks. Package tests and agent reviews **do not prove better
human comprehension**. [Testing and limitations](docs/testing.md) explains what
can be checked offline and what requires a real rehearsal.

## Related projects

- [AI Research Skills](https://github.com/WenyuChiou/ai-research-skills) — research workflow catalog.
- [Academic Writing Skills](https://github.com/WenyuChiou/academic-writing-skills) — manuscript writing and revision.
- [Agentic AI Learning Roadmap](https://github.com/WenyuChiou/awesome-agentic-ai-zh) — learning paths and curated resources.

This package follows their restrained research-tool visual style. It does not
include personal recordings, unpublished study materials, or user-specific coaching files.

## Contributing and license

Useful contributions include anonymized failure cases, clearer explanations,
portable packaging fixes, and documented host checks. Never submit confidential
papers, participant records, or recordings without permission. Run
`python -m unittest discover -s tests -v` before proposing changes.

[MIT](LICENSE). Visual asset notes and generation prompts are in
[docs/assets/prompts.md](docs/assets/prompts.md).
