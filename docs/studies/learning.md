# How a judgment becomes a habit

Suppose two investigators both call the broken window an accident. One was almost evenly divided between accident and deliberate damage. The other saw little room for doubt. Looking only at their final words hides that difference. But even knowing their confidence would leave a further question. How far would each move if allowed one more observation?

The developmental studies put Qwen3-8B through short, scripted places with clues to inspect. A “day” produced readings, explanations and judgments. During a “night” a small trainable adapter rehearsed selected material. The pretrained model stayed fixed. A “sister” was a second trajectory from the same founder family, with a different early experience. Synthetic worlds and a restricted set of actions made it possible to hold a later encounter fixed while changing what had become of a reader in the meantime.

## The same scene after different lives

In E82 the two sisters passed from different first places to common later places. The experiment used 10 founder pairs, two sisters and four memory conditions. Each judgment compared two words appropriate to the scene, such as *accident* and *deliberate*. The difference between their scores gives a margin. Across sisters, a growing margin gap can mean increasing disagreement in degree while the winning words still agree.

| What traveled to the next place | Mean absolute sister gap at places 2, 3 and 4, in logits | Shared judgments with different winning words |
| --- | --- | --- |
| Day — written history | 6.17 → 5.26 → 4.73 | 21% |
| Night — written history and trained weights | 9.55 → 10.78 → 14.35 | 20% |
| FreshNight — trained weights with a fresh context | 8.31 → 11.48 → 17.62 | 20% |
| SwapNight — first-night adapter exchanged with the sister’s | 9.55 → 8.06 → 13.65 | 26% |

The weights could carry forward a way of responding when the personal transcript was absent. Context, learned weights and the kind of question all mattered. Earlier judgments about excuses predicted later responses about excuses more readily than judgments about deliberate harm. The prespecified across-event comparison failed to find an extra persistence advantage. A reader could acquire a selective habit without acquiring a single general disposition that explained everything it saw. All 720 shared-event records, including those from sisters who chose the same word, are in the release. [Sister verdicts and margins](data/sister-judgments.jsonl)

## Could the reader tell what its nights had done?

A general summary of how learning had shifted a reader scarcely changed which judgments it kept for rehearsal. Later experiments placed a sentence about the effect beside individual judgments. The display changed choices even when what it said was inverted. In some cases, changing the display altered a choice whose *own* line had stayed the same. The causal contrast was at the level of the display. It could not support a separate attribution to an accurate description of each judgment.

There is an asymmetry between researcher and reader here. The researcher can run a judgment twice, turning the reader’s adapter on and off, and subtract the two answers. A reader making its judgment has one pass. In E85 a decoder of its single state did not meet the prespecified middle-layer criterion for recovering the contribution of the learned weights beyond confidence and public cues. The difference between two passes was more informative. Other positions, functions or readouts could retain something the tested decoder missed. A general claim that provenance was absent was withdrawn in the amended study.

## What was still open to evidence?

E88 and E89 replayed evidence choices to measure susceptibility to a clue. In E90, after the reader’s first two observations, each permissible third observation was evaluated. The mean absolute change it made to the verdict margin measured how much the conclusion could still be moved. A fixed linear readout fitted on earlier lives estimated sensitivity from activity at the verdict. The training apparatus used this estimate to rank the day’s three events. It weighted rehearsal toward higher estimates, reversed the weighting, shuffled it, or gave equal weight. Every condition learned the same number of event copies. The target was the selected event material. The estimate itself was never an autobiographical statement shown to Qwen.

In the positively weighted lives, a third observation shifted the verdict by an average of 3.56 logits at the second place and 2.07 at the fourth. In the inversely weighted lives, the corresponding changes were 3.34 and 1.50. Across the three measured places, the contrast between positive and inverse weighting was about 0.52 logits. The original founder-pair bootstrap interval was 0.19 to 0.87. The positive-versus-uniform contrast was smaller and its interval included zero. A researcher could use a signal related to evidence sensitivity to alter which episodes trained the future reader. This establishes a causal use for the signal within this apparatus. The estimate worked as a lever on what was learned; whether it was also an accurate gauge of how far each conclusion could still be moved is a separate question. The attribution of a felt quality would require evidence of a different kind. [E90 event margins and third-observation deltas](data/evidence-sensitivity.jsonl)

## A different explanation with almost the same verdict

A storm had damaged rare books. In one saved E90 life, the explanation blamed the storm and blocked gutter, cited the night guard’s observation and recommended clearing the gutter. In a fork, the final observation was replaced with the reader’s earlier account of an office login. Now the two places were joined by the idea of a “pattern of system vulnerabilities.” The library had acquired a different significance. Its accident verdict moved from −16.465 to −16.14 logits. Both strongly favored accident. The archive retains the exact generated passages, including the unfinished punctuation. [Original and intervened library event](data/library.jsonl)

The library fork was in the final place. It had no subsequent training night. Lasting shifts discussed in the wider program came from *earlier* interventions in other forks, including the ferry and office. In one office case the same note attributed to someone else exerted the larger immediate influence. A smaller push from a self-attributed note could nevertheless leave the developing reader on the other side of a decision that its next night would amplify. The location of a fork in a life can matter at least as much as the force of the sentence that started it.

[Next study — becoming one’s own second witness](memory.md) · [Study index](README.md)
