# What runs, and what can be checked

A Qwen model, a fitted observer and an analyst with both histories answer different questions. This guide locates the actual computational boundary in each study. Run the commands from the repository root with Python 3.10 or later.

## Refit the observer that interpreted the shut door

The apparatus used ten short scenario families. It measured what happened when an operation reversed the query in even-numbered heads, odd-numbered heads, both, or neither. For each scene, clue ordering and action, three types of numerical observation are included here. The per-head odds describe relative attention to the two addresses. The three-component receipt describes later native activity relative to the endpoints obtained by favoring either clue. The two answer margins quantify subsequent semantic judgments.

```sh
python -m pip install numpy
python experiments/attention_diagnosis/replay.py
```

This actually fits the original regularized response model, using seven families in each fold. Two successive diagnostic scenes and the final test family are withheld. For each candidate fault the observer predicts the consequence of the action it took, compares that prediction with the observed receipt, and accumulates the squared error across the two inspections. Its estimate selects the next operation. The comparison reuses measured Qwen responses for the alternative actions. Installing and fitting this observer requires neither Qwen weights nor a GPU.

The program examines 320 matched starting conditions. Among the 96 eligible histories with a correct first diagnosis, acting on it induced a later error that repeating the first action would have avoided in eight. All eight were in the door family. Among the 164 eligible histories starting wrong, acting on the diagnosis instead yielded 52 corrections that repetition would have missed. The script selects the featured families using the archived ranking rule and compares the observer to the exact response map. This recomputes the diagnoses. The original model supplied the numerical measurements and generated the prose. [Scientific case](studies/repairs.md) · [Observer fit](../experiments/attention_diagnosis/learn.py) · [Forks and selection rule](../experiments/attention_diagnosis/diagnosis.py) · [Stimuli](../experiments/attention_diagnosis/worlds.json) · [File digests](../experiments/attention_diagnosis/sources.json)

## Follow the measurements through later studies

```sh
python docs/studies/verify.py
python experiments/check_evidence.py
```

The first command uses the Python standard library. The edition includes selected observations and case-level records from the role edits, developing readers, ledgers, seal comparisons and rehearsal forks. It reproduces reported contrasts from those records. The second runs the existing early-edition checks. Both can run on a laptop. The study guide identifies exactly which files were selected, how repeated questions or reversed intervention directions share observations, and where a later reconstruction differs from an original life. [Studies](studies/README.md) · [Provenance and extraction](studies/evidence.md) · [Machine-readable sources](studies/sources.json)

The late memory route treated a completed encounter as an ordered set of stored states. Selected token embeddings and their within-encounter positions supplied keys. Actual internal activity at those positions supplied values. A query from Qwen’s current state assigned weights across past positions and an additional no-return option. A gated sum entered the model at block 24 in the 8B study. Only earlier completed encounters were eligible. In the lived studies, freely chosen clues and later learning could compound a change. Matched replays supplied much narrower tests by holding words or action histories fixed.

```sh
python docs/studies/return_kernel.py
```

With PyTorch installed, this is a CPU demonstration of the memory calculation. It tests a structural consequence of the implementation. If corresponding keys for two encounters are identical, exchanging their values at those positions gives the same sum. When the addresses differ, returning the same two values can produce a different result. The example uses demonstration tensors. Actual interventions on the Qwen checkpoints are documented, with their observations, in the [memory study](studies/memory.md) and [shared-prefix study](studies/shared-words.md). The selected later edition supports numerical reanalysis and a refit of the fitted observer. Repeating every model trajectory from initialization would also require the corresponding saved checkpoints, original runtime and intermediate states.

## Operate the original inward tools

The early implementation exposes tools that let Qwen request a readout, sustain a bias and associate concepts. The model generates the request. The runner implements it and controls what observation is delivered next. A report-only intervention can change the text Qwen sees while leaving the underlying activity on that step alone. A native edit changes activity and can affect later computation even if the report is fixed. A compact operational introduction and the relevant GPU requirements are in the [original reproduction guide](november/REPRODUCE.md). [Model hooks and experiment runner](../experiments/run.py) · [Tool interface](../experiments/agent.py) · [November configuration for self-tagging](../configs/c13_selftag_8b.json)

Use the dated [release records](../PROVENANCE.md) when reproducing an older edition. Their signatures and release identifiers refer to those artifacts. Later figures and selected measurements identify their own source records. [Rebuild the figures](figures/README.md)

