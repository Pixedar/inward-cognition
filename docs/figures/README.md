# Figure data and rendering

The figures display different kinds of evidence. A row in the repair figure is a counterfactual action at one point in a selected history. A point in the source-trace plot is an aggregate over matched histories. Their denominators answer different questions.

## Two readers of a repaired interpretation

<picture>
  <source media="(max-width: 550px)" srcset="reading-routes-phone.png">
  <img src="reading-routes.png" alt="Role errors before and after the edit, by output route">
</picture>

At the inn Emma wrote down a recipe dictated by Tom. The two questions concern the roles of the same two people. Qwen answered directly, generated another account and read it, or answered from a four-segment representation. Errors before and after the position edit were respectively 1→0, 0→1 and 1→1. This is an individual 8B case, family *recipe*, order 1, assignment 1. [Role study](../studies/repairs.md)

## A correction that misses the narrator

<picture>
  <source media="(max-width: 550px)" srcset="correction-story-phone.png">
  <img src="correction-story.png" alt="Three steps of the workshop case: Qwen narrates its own activity wrongly, an edit inside Qwen corrects its answers, and it narrates the same wrong sentence again">
</picture>

A drawing of one recorded case, not a measurement: Qwen3-8B, family *apprentice*, order 0, assignment 1. The source sentence named Ben as the teacher; Qwen’s account, written from four compressed segments of its own activity, named Anna. The middle card stands for four checks on who had learned and who could supervise, all of which favored the right person after the edit. The third card is the next account, written from a new compressed reading of the edited activity. The routes figure above shows the related recipe case. [Role study](../studies/repairs.md) · [Workshop records](../studies/data/role-text.jsonl)

## Four inspections after one diagnosis

![Second inspection and subsequent diagnosis of each head group](door-diagnosis.png)

The initial diagnosis correctly identified both groups as reversed. Each row begins again before the second inspection. The first column identifies the compensating operation actually performed. The next columns compare the fitted observer’s diagnosis and the unique minimum-error diagnosis under the known response map. Relative to the second action, all four fitted diagnoses would call for a different action next. These alternatives were measured at a single step in a history. [Refit the original observer and reproduce all four rows](../implementation.md)

## Distance and what a difference tells you

<picture>
  <source media="(max-width: 550px)" srcset="source-trace-phone.png">
  <img src="source-trace.png" alt="Distances and orientation successes across source, desk memory, and two layers in a later prompt">
</picture>

The upper axis uses logarithmic spacing for mean distances between normalized states. A tenfold contraction therefore occupies the same vertical interval at every height. The lower axis counts held-out pairs whose source differences align positively with a reference from another founder family and other settings. Four related readers and three settings supply twelve paired observations per checkpoint group. From the receipt, through the desk memory, to the new prompt at block 24, the native difference becomes much smaller while all twelve pairs can still be oriented. Six blocks deeper the difference grows while its common direction becomes less reliable. Agreement of paired differences measures information accessible to the external test. To ask how Qwen used those histories, see the [ledger and memory comparisons](../studies/memory.md).

## A loop that looks inward

<picture>
  <source media="(max-width: 550px)" srcset="inward-loop-phone.png">
  <img src="inward-loop.png" alt="The world passes through its own process of interpretation to meaning, with a dashed loop that examines and changes the process">
</picture>

A conceptual picture, not a measurement. The world passes through a process of interpretation to meaning; the dashed loop examines and changes that process, and the faint lines beneath it stand for the states it has passed through. The experiments follow parts of this loop inside Qwen, each in its own system and history; none has yet shown one developing reader going all the way round. The article tells the same loop with its own opening scene, a neighbor’s slammed door ([desktop](inward-loop-door.png) · [phone](inward-loop-door-phone.png)). [Rehearsal](../studies/shared-words.md) · [Learning](../studies/learning.md) · [The wound](../science/meaning.md#when-a-doorway-became-a-wound) · [Repairs and the door](../studies/repairs.md) · [Memory and hidden colors](../studies/memory.md) · [The returned word](../science/meaning.md#the-word-that-came-back)

## Two ways to turn an instrument inward

<picture>
  <source media="(max-width: 550px)" srcset="two-ways-phone.png">
  <img src="two-ways.png" alt="An attached observer over a landscape of Qwen's activation patterns, and Qwen reading words from its own activity and choosing edit tools">
</picture>

Also conceptual, and the same drawing as in the article, rendered from its page. The attached observer, or external reader, is a small network attached to Qwen3-8B. It measures activity at block 24, forecasts its own attentional pull, and in live runs can write selected content into block 16. The inward tools turn a measurement into words with an instrument, such as the Jacobian lens, and let Qwen call steering, watch and rule tools. [External-reader archive](https://github.com/Pixedar/self-modeling-observer) · [How the tools work](../science/meaning.md)

## Rebuild

```sh
python -m pip install matplotlib
python docs/figures/plot.py
python docs/figures/concepts.py
```

[Figure values and original file digests](observations.json) · [Rendering code](plot.py). The case records carry their source identifiers and all conditions used by the figures. Reading colors is optional: the paired rows state their values in words, and the lines in the source trace use both marker shape and line style.

## How self-observation changes the way a model interprets the world

`lens-loop.png` (phone: `lens-loop-phone.png`) opens the article. Its left side is an illustration of the question, not a result: a lens that examines how it bends what passes through it and is reshaped by what it finds; the faint dashed outlines are shapes left by earlier looks, so each new look passes through what earlier looks left behind. Its right side tells the door case from [the repair study](../studies/repairs.md): an instrument had correctly diagnosed a fault in Qwen’s attention, and the two branches differ only in whether the next inspection acted on that diagnosis (operation 3) or repeated the earlier one (operation 0). The explanations and the advice paraphrase the recorded answers in [`../studies/data/door-and-wave.jsonl`](../studies/data/door-and-wave.jsonl); “social intent” and “physical cause” summarize those explanations and are not separate measurements. The lens shapes are symbolic. Drawn by `concepts.py`.

## Same words, different past

`same-words.png` (phone: `same-words-phone.png`) illustrates [the rehearsal study page](../studies/shared-words.md). It draws the rehearsal pair `3_1_rewrite_rehearsal`. Its texts are the generated sequences in [`../studies/data/rehearsal.jsonl`](../studies/data/rehearsal.jsonl): the same 23 tokens, then “metronome” after one history and “cymbal crash” after the other. The exchange is the `0/past` result in [`../studies/data/prefix.jsonl`](../studies/data/prefix.jsonl): the block-30 activity at every position before the last word was taken from the other history, and the next word switched. In the opposite direction (`1/past`) it did not switch, and only the complete exchange (`1/all`) did. Both baseline margins were one bf16 step (0.0625 logits), so the two words were nearly tied. The cells are a schematic of positions, not measured values. Drawn by `concepts.py`.
