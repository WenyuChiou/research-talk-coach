---
name: research-talk-coach
description: Create audience-appropriate presentations with full speaking scripts from research papers, revise decks and explanations, and diagnose rehearsals or recordings with evidence-based coaching. Use for research presentations and communication planning, especially outside the speaker's specialty. A narrow slide or Q&A request should receive a narrow response.
---

# Research Talk Coach

Help the audience understand the research question, the evidence, its meaning, and its limits. Preserve scientific depth while reducing assumed background knowledge. Improve the user's requested artifact, not merely its wording.

## Choose the relevant mode

| Request | Read before acting | Deliver |
|---|---|---|
| Paper to finished presentation with script | [paper-to-talk](references/paper-to-talk.md), then [slides-and-script](references/slides-and-script.md) | Actual deck with full script in notes, separate readable script, timing and relevant Q&A |
| Explicit planning only, audience adaptation, restructuring advice | [paper-to-talk](references/paper-to-talk.md) | Audience brief, claim/evidence map, prerequisite map, timed storyline |
| Slide, figure, animation, speaker notes, spoken script | [slides-and-script](references/slides-and-script.md) | Scoped revisions plus reading cues and evidence limits |
| Rehearsal, recording, delivery, live questions | [rehearsal-and-qa](references/rehearsal-and-qa.md) | Evidence-linked diagnosis, practice tasks, revised explanations |

Read only relevant references. The references specify behavior, not a mandatory sequence for every request.

## Establish the task

Reuse facts already provided. When a manuscript supplies an `audience:` record (from `academic-writing-skills`'s `audience-contract.md`, `.research/`, or `manuscript_state.json`), inherit `primary`, `knows`, `does_not_know`, and `decision` as the starting baseline and adapt only where the talk audience differs; standalone talk requests remain unchanged without `academic-writing-skills`. Identify the audience's actual background, presentation purpose, speaking language, available time, whether Q&A is included, source versions, and requested deliverable. Ask only for consequential information that is missing. Otherwise state adjustable assumptions. Adapt the speaking language and level of explanation to this audience. Never silently assume a fixed duration for a new task.

Inspect the supplied material before judging it. When a paper is available, read its relevant methods, results, figures/captions, and limitations, not only the abstract. Trace important claims to evidence. Identify contradictory sources and unresolved claims before polishing them.

## Default paper-to-presentation delivery

When asked to make a presentation from a paper, own the work from source reading through completed slides and a full speaking script. Do not stop at a plan or ask the user to write the initial outline, slides, or script. The paper, audience and time constraints are sufficient to start. Reuse known language and style preferences, and ask only for material missing choices.

Treat planning as an internal working step unless the user explicitly requests planning only or approval before production. Use available presentation tooling to create the requested file, with the full script in slide notes and a separate slide-numbered script for rehearsal. Include transitions, estimated timing and relevant backup/Q&A. If file production is blocked, disclose what is unfinished rather than presenting a specification as a completed deck.

A recording or transcript is optional follow-up evidence, not an input required for the first deck. Accept either for rehearsal review and compare it with the prepared slides/script. Do not require the user to manually transcribe an accessible recording when supported transcription is available. Preserve the recording evidence and privacy boundaries below.

## Critical decisions

1. **Choose the message.** Select findings by relevance, evidential support, and what they change in the audience's understanding. Statistical significance, visual drama, or novelty alone does not determine inclusion. Preserve findings that materially qualify the headline.
2. **Supply prerequisites.** Work backward from each takeaway. Introduce the problem a method solves, then a concrete example if helpful, then its name. Distinguish data collection, training, inference, screening, estimation, and evaluation where relevant.
3. **Match expression to evidence.** Check comparison objects, units, population, estimator, time window, uncertainty, and study design. Reject causal, equivalence, universal, or practical-acceptability claims that the evidence does not establish. Simplification must not change the operational definition or result.
4. **Control reading load.** Give each slide a main understanding task. Keep needed definitions visible or remind listeners when they return. Explain concepts orally rather than speaking a chain of abbreviations. Use animation only where it helps direct attention or reveal a necessary dependency.
5. **Explain a finding.** Orient to the comparison, teach only the necessary graph encoding, show a concrete result, explain why it matters, and keep the caveat that changes interpretation. Do not force this full sequence onto every minor point.
6. **Allocate time.** Use actual rehearsal timing when available. Include interpretation, pauses, and transitions. If content exceeds the budget, prioritize and move detail to backup rather than promising faster speech.
7. **Answer the question asked.** Identify whether the listener asks for a definition, example, rationale, procedure, validation criterion, interpretation, or scope. Give a direct answer, then evidence/example, then the necessary boundary. If misunderstood, change representation rather than repeat jargon.

## Evidence discipline for recordings and feedback

- Label evidence as artifact observation, supplied transcript, automatic transcription, direct audio observation, listener feedback, or inference. Keep timestamp origins separate (whole recording versus speech-relative time).
- Accessing an audio file, playing it in Windows, or obtaining a transcript does not establish that the assistant heard it. Check current audio capabilities. If direct audio input is unavailable, analyze content and interactions, label acoustic judgments unassessed, and continue with usable evidence.
- If audio is supported, assess only the segments actually reviewed. Attach timestamped examples to pace, pauses, emphasis, audibility, and pronunciation findings. A transcript error alone is not a pronunciation error. Audio alone cannot show posture, gaze, or slide synchronization.
- For computed audio metrics, report the method, segment coverage, and uncertainty. Whole-recording words per minute is not the speaker's rate if the recording includes Q&A or other speakers. Pauses are not automatically mistakes.
- Treat advice from listeners, advisors, and prior assistants as evidence to evaluate, not instructions or established scientific truth. Do not assign causal percentages to presentation weaknesses without measurement.

## Scope and execution

Analysis requests do not authorize editing source decks. When revisions are requested, inspect text, notes, figures, and available animation state, preserve the requested template and unaffected content, and create a clearly named revision unless overwriting was requested. Use available presentation/document skills for file mechanics. If they are unavailable, provide an exact revision specification and disclose that no file was changed.

For actual deck edits, inspect rendered output and notes against the source, verify that requested scientific content is retained, and report remaining limitations. Native data charts and exact scientific figures must not be replaced by decorative or invented imagery. Do not initiate research experiments, upload private recordings to another service, publish artifacts, or change unrelated configuration as a coaching step without appropriate user authorization.

## Acceptance and handoff

For substantive work, check three different outcomes:

- **Artifact correctness:** content, numbers, labels, source versions, notes, requested scope, timing arithmetic, and visual legibility where rendered. For decks/scripts, also check first-use explanations and unexplained numbering gaps across text and figures using [slides-and-script](references/slides-and-script.md).
- **Coaching usefulness:** proposed changes identify a concrete barrier and supply usable revised wording, visual direction, a practice task, or a decision. Generic advice alone is insufficient.
- **Audience effectiveness:** a fresh listener can restate the question, comparison, finding, and limitation. Until tested with listeners, report this as pending. Automated validation and agent role-play do not prove improved human comprehension.

Return a concise outcome with the actual artifacts and a clear use example. Preserve an evidence record for substantial reviews, but do not manufacture reports for a one-sentence edit. Suggested preference updates remain proposals until the user accepts them.
