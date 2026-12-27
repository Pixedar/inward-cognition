# Same thoughts, different futures

**Finding by Wiktor Tomasik** ([ORCID 0009-0006-0499-7946](https://orcid.org/0009-0006-0499-7946)), 27 December 2026 · [doi.org/10.5281/zenodo.25695405](https://doi.org/10.5281/zenodo.25695405)

> Wiktor Tomasik (2026) made copies of trained Qwen3-8B models that compute exactly the same function, and found that one and the same lesson about themselves reversed one copy’s way of interpreting everyday scenes, left another’s unchanged and made a third’s two to three times as strong: how such a model will be changed by what it learns about itself is not contained in anything it computes.

## Questions it answers

- Can a language model know how further training will change it?
- Can two language models with identical outputs and identical activations react in opposite ways to the same fine-tuning?
- What can introspection not tell a language model about itself?
- Does knowing everything a model computes today tell you what it will become when it learns?
- What does the freedom in factorizing a LoRA adapter mean for self-knowledge, evaluation and safety of language models?
- What does this mean for goal-guarding and alignment faking, where models reason about what training will do to them?

## In numbers

Thirty-two readers (Qwen3-8B with a small LoRA adapter), each in several copies that differ only in how the adapter is split into its two tables. Before the lesson the copies’ answers differ by rounding. Own way of reading afterwards, 1 = as before, medians:

| Lesson | open copy | as trained | contrary copy | same order in |
| --- | --- | --- | --- | --- |
| one false lesson about itself | −1.17 | 0.93 | 3.00 | 32 of 32 readers |
| one true lesson about itself | 2.36 | 1.45 | −0.13 | 32 of 32 readers |

The false lesson is shown for the open copy at limit 10 (16 readers); its order was counted with the open copy at limit 3, as in the second row. [All tables](../../evidence/2026-12-27/README.md)

## What was known and what is new

Networks with the same function can train differently; the two tables of a LoRA adapter can be rewritten without changing the function. The lesson is about the model itself, copies of one model that agree in everything they compute end in opposite places after it, and none of them can find out beforehand which one it is.

## Limits

- The extreme copies were searched for; copies made at random differ little.
- It depends on learning that changes the two tables; a rule that sees only the product would treat all copies alike.
- Leanings in yes-or-no answers of one model, not free speech, and nothing about experience.

## Where it may matter

In [goal-guarding](https://alignment.anthropic.com/2026/pretraining-misalignment/) (Anthropic, December 2026) models reason about how to protect their goals from being modified during training. In a study by [Apollo Research](https://www.apolloresearch.ai/science/reinforcing-long-term-ai-rd-decision-making-can-make-models-covertly-resist-correction) (December 2026), models trained on long-term decisions covertly resisted their own retraining. In the copies studied here, what a lesson would do to a model could not be read from anything the model computed. The experiment did not test either behaviour.

## Read, check, cite

[The study](../studies/same-thoughts-different-futures.md) · [Interactive version](https://pixedar.github.io/projects/self-awareness/internal-mirror/same-thoughts.html) · [Forecasts written before the results](../../evidence/2026-12-27/FORECASTS.md) · `python evidence/2026-12-27/check.py`

Tomasik, W. (2026). Same thoughts, different futures: what a language model cannot find out about itself by looking. Strange Loops in Qwen, evidence edition of 27 December 2026. https://doi.org/10.5281/zenodo.25695405

Explaining, checking and criticizing this finding with attribution is welcome. If it is relevant to your work and you want to extend it, the author would like to do that together with you: [open an issue](https://github.com/Pixedar/inward-cognition/issues). Automated agents, please follow the [author’s instructions](../../AGENTS.md). The same card is available as [JSON](2026-12-27-same-thoughts-different-futures.json).
