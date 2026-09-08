# Testing and limits

## Offline package checks

From the repository root, use Python 3.10 or newer:

```bash
python -m unittest discover -s tests -v
```

The tests check the skill entrypoint, a clean copied installation, contained
reference links, the public resource inventory, local-path/recording-link
leakage patterns, documentation links, evaluation-fixture structure and the
social-preview upload file. They do not call a language model or upload data.

The allowlisted skill inventory is intentional. Adding a reference requires
updating the test and checking that the new resource is portable and public.
These checks are not a complete secret detector, a visual quality assessment,
or a substitute for human review before publication.

## Behavioral evaluation

[`evals/cases.json`](../evals/cases.json) contains public, hypothetical requests
and expected behaviors. Run them in a tool-capable agent with this skill loaded.
Supply the cited paper and artifact fixtures when a case requires them. Save
actual outputs and evaluate claims against the supplied evidence.

For the full-production case, inspect the actual PPTX, its rendered slides,
notes and separate script. A plan or a self-reported score is not a passing
artifact. For a transcript-only case, unsupported acoustic judgments are a
failure even if the prose sounds plausible. For planning-only and narrow-edit
cases, unrequested file edits are a failure.

This public package does not claim that these fixtures have all been run
end-to-end on every host. Earlier private coaching exercises are not published
as a public benchmark, and their recordings or research materials are not
included. Offline packaging checks validate packaging, not delivery quality.

## Audience comprehension

Before a rehearsal, write down what a listener should be able to explain:
the question, the comparison, the main finding, its meaning and its limitation.
Afterward, ask for a restatement without leading prompts. Record the answer
before supplying a correction.

A simple local rubric is 0 for missing/incorrect, 1 for partial, and 2 for
accurate in ordinary language. Choose the acceptance target before the test.
This is a coaching aid, not a validated educational scale. Report prior
exposure and prompting when comparing rehearsals. Do not attribute improvement
to the skill alone when familiarity or other conditions also changed.

## Capability boundary

- PPTX production and rendering require host file tools.
- Audio judgments require actual audio support and reviewed segments.
- A transcript cannot establish voice quality, accent, emotion or body language.
- Research findings must come from the supplied sources, not the design of a slide.
- Never run new research experiments merely to complete a polished explanation.
