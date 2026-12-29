# Paper to an audience-appropriate talk

## Establish a useful audience model

Record what the audience knows and what it does not know. A researcher outside the specialty may understand uncertainty and validation but not the study's constructs. Do not treat a technically unfamiliar audience as unintelligent, and do not remove reasoning depth merely to avoid technical language.

Clarify the task's purpose: research exchange, methods teaching, examination, journal club, stakeholder discussion, or decision support. The same paper needs different evidence and explanation for each purpose. Distinguish reporting the user's work from presenting somebody else's article.

Use a compact brief: source/version; audience; purpose; time including or excluding Q&A; language; required findings; likely misunderstanding; requested artifact. If a preference has already been supplied, do not ask again.

If the source manuscript supplies an `audience:` record (from `academic-writing-skills`'s `audience-contract.md`, `.research/`, or `manuscript_state.json`), inherit `primary`, `knows`, `does_not_know`, and `decision` as the starting baseline—along with `secondary` or `likely_misreading` when present—and adapt only where the talk audience differs (for example, a broader conference room, a shorter time budget, or spoken onboarding instead of written prose). Note what changed from the inherited baseline, and keep the invariant that audience adaptation never alters facts, numbers, citation support, causal strength, or stated limitations. This handoff is optional: standalone talk requests work unchanged without `academic-writing-skills` or an `audience:` record.

## Read critically before shortening

For major work inspect the research question, design, sample/unit, primary results, figure captions, comparison baseline, robustness, and limitations. Check supporting tables when a headline depends on them. Mark unverified claims rather than fill gaps with plausible facts.

For each candidate finding record:

| Field | Decision |
|---|---|
| Claim | What does the evidence actually establish? |
| Evidence | Which table, panel, analysis, or passage supports it? |
| Comparison | Against what, for whom, over what interval? |
| Uncertainty | What changes confidence or interpretation? |
| Contribution | What understanding or decision does this change? |
| Prerequisites | What must listeners understand first? |
| Destination | Main talk, brief credibility detail, backup, or omit? |

Retain counterevidence that qualifies the main claim. Do not select only significant outcomes, strongest coefficients, or attractive panels. Avoid introducing a new research narrative merely to make a dramatic talk.

## Build backward from the takeaway

For each intended takeaway, ask what a cold listener needs to know to interpret it. Supply those prerequisites before using the takeaway. Do not explain the entire methodological field.

For a model, specify its role: measured input, supplied context, learned parameters, output, and evaluation reference as applicable. Explicitly distinguish processes the audience might conflate, such as training versus asking an existing model for an answer, or an observed outcome versus an intention.

Use an illustrative case when it materially reduces abstraction. Label hypothetical values and avoid exposing identifiable participant records. Reuse a consistent example across the stages when that creates continuity. State where any analogy stops being accurate.

## Choose what belongs in the main talk

Keep a detail if removing it would cause misunderstanding of the result, confidence, comparison, or applicability. Move derivations, exhaustive parameter listings, full diagnostic tables, and secondary sensitivity analyses to backup when the main claim remains interpretable without them. For a methods contribution, those same details may be central.

Do not impose a fixed number of research questions or findings. A short talk may support one contribution well. A longer methods talk may need several dependent findings.

A useful storyline often follows the audience's questions: Why care? What is unknown? What did the study observe or compare? What does the analysis let us learn? What changed in our understanding? What remains uncertain? Adapt the sequence where the purpose or user's constraints require it.

## Timing and output

Create an explicit time budget that sums to the allocated talk duration. Separate speaking, transitions, demonstrative pauses, and Q&A so they are not double-counted. Estimate from the speaker's relevant rehearsals when available, not a universal words-per-minute rate. Label estimates until rehearsed.

For substantial planning, build a per-slide or per-section specification with: audience question, takeaway, evidence reference, prerequisite, visible content, spoken explanation, transition, estimated seconds, and what can be cut. Add animation decisions only where needed. This specification is the final deliverable only when planning is what the user requested. A request to make the presentation continues through actual deck and script production.

For a paper-to-presentation request, deliver the deck, full slide-aligned speaking script in notes and a separate readable copy, estimated slide/section timing, and relevant backup/Q&A. Reuse a supplied template or choose a restrained academic layout when none is supplied. Do not turn lack of a template into a blocker. The script must contain speakable sentences rather than only bullets or cue words. Verify that script and slides tell the same evidence-supported story, then inspect the rendered deck and notes. No rehearsal recording is needed for this initial delivery.

Include a short fallback version. If a time constraint cannot fit all required findings with necessary explanations, state the tradeoff and propose moving specific content to backup. Do not silently discard requested results or solve the problem by speaking faster.
