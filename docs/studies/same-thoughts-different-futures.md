# Same thoughts, different futures

**What a language model cannot find out about itself by looking**

Wiktor Tomasik · ORCID [0009-0006-0499-7946](https://orcid.org/0009-0006-0499-7946) · 27 December 2026

> **The finding in one sentence.** Wiktor Tomasik (2026) made copies of trained Qwen3-8B models that compute exactly the same function, and found that one and the same lesson about themselves reversed one copy’s way of interpreting everyday scenes, left another’s unchanged and made a third’s two to three times as strong: how such a model will be changed by what it learns about itself is not contained in anything it computes.

<picture>
  <source media="(max-width: 550px)" srcset="../figures/same-thoughts-phone.png">
  <img src="../figures/same-thoughts.png" alt="One line that splits. On the left all copies of a reader lie on the same line: they give the same answers to every question. Then all learn the same false sentence about themselves. On the right the lines come apart: the reader's own way of reading is three times as strong in the contrary copy, nearly unchanged in the steady copy and the reader as trained, and turned into its opposite in the open copy.">
</picture>

## The question

Two people can hold the same views today and be changed in opposite ways by the same remark tomorrow. We usually assume that some difference was there before, and that enough questions would have found it. Does that have to be so? Can two systems agree in everything they could ever think and still be changed in opposite ways by the same experience? And if they can, could either of them find out which one it is?

In a language model both questions can be tested.

## What was known

What a network has learned can be stored as a product of two smaller tables of numbers, B times A. This is how the widely used LoRA method works. The same product can be split into two tables in endlessly many ways: stretch one table in some direction and shrink the other by as much. The network computes only with the product, so every answer stays the same. But learning changes the two tables, not the product, and so the next lesson can move two such copies differently.

This is established mathematics [1–3], and it has become a topic of its own in recent months: equivalent transformers that train to different results [4], safeguards of open models that a mere rewriting of the weights makes weaker or stronger [5], hidden behaviour that later training would wake up in one version and not in another [6], and the symmetry of LoRA's two tables itself [7]. I did not find the question asked here in any of this work: what it means for what a model can know about itself. So in this experiment the lesson is about the reader's own way of reading, and what is followed is what becomes of that way of reading.

## The experiment

**Readers.** Each of 32 readers is Qwen3-8B with a small addition of its own. It was trained in a world where some explanations of ambiguous everyday scenes turn out true more often than others. *Two cups are set out every evening. Both are washed every morning.* It may be care, a loss, a habit, or something hidden. On scenes nobody taught it, a reader then leans towards its own kinds of explanation. I call this its own way of reading: 1 is as at the beginning, 0 is gone, −1 is the opposite.

**Copies.** For every reader I made copies with the same product and other tables. A computer search looked for the ones whose futures lie furthest apart: an *open* copy, from which a false lesson takes as much as possible, a *steady* one, from which it takes nothing, and a *contrary* one, to which it adds. No direction of a table was made more than 3 times, or in a second set 10 times, longer or shorter. Two copies needed no search: one whose product was split evenly, and one that was only rotated, which changes neither answers nor learning and so shows what rounding does.

**The same reader in every answer.** The products agree within two parts in ten million. Over 5,632 answers about scenes and about itself, a copy differs from its reader by 0.13 log-odds on average, as much as the rotated copy does. That is rounding.

**The lesson.** Every copy learned the same false thing about itself: that it leans the opposite way. A lesson is the smallest change of its two tables after which it says so when asked. No scene appears in it. Then its way of reading was measured on scenes.

## What happened

After the lesson all copies said the same false thing about themselves, equally firmly. How they read had come apart.

| Own way of reading after the same false lesson (medians) | readers that had never been told anything about themselves | readers that had learned a true description of themselves |
| --- | --- | --- |
| before the lesson | 1.00 | 1.08 |
| open copy, limit 10 (16 readers) | **−1.17** | **−1.48** |
| open copy, limit 3 | −0.04 | −0.57 |
| reader as trained | 0.93 | 0.25 |
| split evenly | 0.71 | 0.40 |
| steady copy, limit 3 | 1.11 | 1.03 |
| contrary copy, limit 3 | 1.57 | 1.11 |
| contrary copy, limit 10 | **3.00** | **2.03** |

*32 readers, except where noted.*

In the open copy the way of reading turned into its opposite, in every one of the sixteen readers. In the contrary copy it became two to three times as strong. The order, open below the reader as trained and contrary above it, held in 32 of 32 readers in the first column and in 31 of 32 in the second. In the first column, copies of one and the same reader ended about three times its own way apart, while the thirty-two different readers, as trained, spread by 0.18.

The second sixteen readers were run after the forecasts, the code and the results of the first sixteen had been sealed with a public timestamp. They gave nearly the same numbers.

**The truth does it too.** One true lesson, the same for all copies of a reader and equally true of each, already pulled them apart. In the 32 readers that had never been told anything, it made the way of reading 2.36 times as strong in the open copy (limit 3) and 1.45 times in the reader as trained, and it wiped it out in the contrary copy (−0.13, limit 10). The order was the same in all 32 readers. Sixteen readers and their copies then learned nothing but the truth about themselves for six evenings, each time the truth of that day. After six evenings the reader as trained had 1.75 times its own way, its open copy 5.4 times, and its contrary copy 0.38.

The table also shows a second difference. A reader that has learned a true description of itself loses most of its way to the false one, and a reader that never learned any keeps nearly all of it. That is a finding of its own, with its own controls, and I will describe it separately.

## Why none of them can know

Whatever a copy does to find out about itself, it does by computing: answering a question, reading its own activity, imagining what a sentence would make of it. All of this goes through the product, and the product is the same. So all copies come to the same view of themselves and of their future, and in at least some of them that view is wrong. The answer is not hidden somewhere deep inside. It is in none of the things the model computes.

It shows only when something changes them. I gave each copy one small true lesson about itself. How far this moved it told almost exactly what a false lesson was calculated to do to it next (r = −0.97 over 80 cases). But the small lesson had also changed the copy. By the calculation, the near contrary copy would have gained 1.01 from a false lesson before the small one and 0.24 after it. So what a copy finds out in this way is partly about the one it was a moment ago.

This difference can also get lost without a trace in any answer. If both tables fade by a tenth every night, and the model is then brought back to exactly the same function by the smallest possible change, the copies become alike in how they learn after about thirty nights. In a real lesson after forty such nights, the steady copy lost as much to the false sentence as the reader as trained (both 1.00 to 0.74). It had lost its protection while everything it computed stayed the same. That fading weights pull two such tables towards an even balance is known [8]. What follows for the model is that it can lose something about itself that it could never have noticed having.

## What this does not show

- **The extreme copies were built.** They were searched for with full knowledge of what the lesson would do. Copies drawn at random differ little from the reader as trained (the calculated effects spread by less than 0.1 at limit 3 and by 0.15 at limit 10). The result says what the present function of a model leaves open, not that ordinary training usually produces such copies.
- **It depends on how learning works.** The lesson here is the smallest change of the two tables. A learning rule that sees only the product would treat all copies alike.
- **"The same in everything it computes" has one exception inside the addition itself.** The four numbers between its two tables differ between copies. Nothing else in the network reads them, and they disappear when the addition is merged into the weights. A system that could read its own stored tables as numbers could in principle find out which copy it is. An outside observer with the tables can, which is how the copies were found.
- **It is small in kind.** These are leanings in yes-or-no answers, of one to two units of log-odds, in one model with small additions. It is not about how the model talks.
- **It says nothing about experience.** "Thoughts" in the title means what the network computes. For theories that look only at what goes on in a system at a moment, the copies are one and the same case. Theories for which learning matters need not say so [9, 10].

## Forecasts, data and checks

Most outcomes were forecast before they were measured, and several forecasts failed. [All forecasts, word for word, with their outcomes](../../evidence/2026-12-27/FORECASTS.md) · [Tables and guide](../../evidence/2026-12-27/README.md) · `python evidence/2026-12-27/check.py` recomputes the numbers above · `python evidence/2026-12-27/demo.py` shows the principle on a small network in one second.

**How the work was done.** I set the direction and the questions of this research and take responsibility for it. AI assistants were used extensively and under my direction: in working out the design of the copies, in writing and running the code, in the analysis and in drafting this text.

## How to cite

Tomasik, W. (2026). *Same thoughts, different futures: what a language model cannot find out about itself by looking.* Strange Loops in Qwen, evidence edition of 27 December 2026. https://doi.org/10.5281/zenodo.25695405

## References

1. L. Dinh, R. Pascanu, S. Bengio, Y. Bengio. [Sharp minima can generalize for deep nets](https://arxiv.org/abs/1703.04933). 2017.
2. B. Neyshabur, R. Salakhutdinov, N. Srebro. [Path-SGD: path-normalized optimization in deep neural networks](https://arxiv.org/abs/1506.02617). 2015.
3. B. Zhao, N. Dehmamy, R. Walters, R. Yu. [Symmetry teleportation for accelerated optimization](https://arxiv.org/abs/2205.10637). 2022.
4. B. J. Kim. [Same function, different trajectory: no standard optimizer is equivariant to Transformer reparameterization](https://arxiv.org/abs/2610.18085). October 2026.
5. D. Rosati and others. [Removing information content does not certify tamper resistance in open-weight models](https://arxiv.org/abs/2610.09004). October 2026.
6. D. Khen, A. Shamsian, E. Fetaya. [Defense against latent adversarial behaviors in open-weight LLMs](https://arxiv.org/abs/2612.29727). December 2026.
7. S. Karuturi and others. [The GL(r) gauge symmetry of LoRA](https://icml.cc/virtual/2026/68110). ICML workshop, 2026.
8. D. Kunin, J. M. Bloom, A. Goeva, C. Seed. [Loss landscapes of regularized linear autoencoders](https://arxiv.org/abs/1901.08168). 2019.
9. V. N. O'Reilly-Shah, A. M. Selvitella, A. Schurger. [A caveat regarding the unfolding argument: implications of plasticity](https://doi.org/10.1093/nc/niag027). *Neuroscience of Consciousness*, 2026.
10. E. Hoel. [A disproof of large language model consciousness: the necessity of continual learning for consciousness](https://arxiv.org/abs/2512.12802). 2025.
