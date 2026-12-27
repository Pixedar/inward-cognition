# How to follow a change through a language model

An apparent change of mind can happen in several places. A model can give a new answer to a question, describe its previous answer differently, attend to a different clue on the next occasion, or acquire a tendency that persists after its written history is gone. These studies intervene at different points in that sequence. They make it possible to discover which readers of an experience actually receive the change.

| Question | Experiment | Evidence to examine first |
| --- | --- | --- |
| Who benefits when an interpretation is repaired? | [The workshop, the recipe and the shut door](repairs.md) | Compare two answers to the same question after the same edit. Then try all four available actions in the door case. |
| What kind of perspective survives a night of learning? | [How a judgment becomes a habit](learning.md) | Follow the two library explanations, then compare how far the *verdict* moved. The night experiments use actual parameter updates. |
| What makes two observations independent evidence? | [A reader that supplied its own witness](memory.md) | Follow a single tray from first estimate to final test. Trace why a later memory could retain the color without giving Qwen a reliable answer. |
| Can two copies that agree in every answer be changed in opposite ways? | [Same thoughts, different futures](same-thoughts-different-futures.md) | Look at how alike the copies are before the lesson. Then follow one reader through its copies after it. |
| What does the past still do when the words are identical? | [One sentence, two computational histories](shared-words.md) | Look at the exact token IDs before the rattle is named. Compare the consequences of changing one position with changing the entire prefix. |

These are successive scientific questions in Wiktor Tomasik’s Qwen research. The dated studies reuse some worlds, initial histories and checkpoints. The two directions of a state exchange and the four repairs attempted in one scene are useful counterfactuals within the same case. They are dependent observations.

## Reproduce the comparisons

From the repository root, run this command with Python 3.10 or later. It reads the published records using the standard library and checks the numerical examples in these studies.

```sh
python docs/studies/verify.py
```

The [evidence guide](evidence.md) specifies how each table was selected, its unit of observation and its provenance. The [memory implementation](return_kernel.py) supplies executable PyTorch code for the original one-read operation and a local check of the identical-address symmetry. The [original experiment instructions](../november/REPRODUCE.md) cover the separately released model runs and their dependencies. The source-record checks here reproduce comparisons on completed later runs. Regeneration of those later training histories also requires their original model and adapter states, prompts and intervention schedules.

[Research introduction](../../README.md) · [Earlier experiment reports and releases](../../EVIDENCE.md)
