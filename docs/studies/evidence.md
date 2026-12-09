# Evidence, transformations and reproducibility

These tables preserve selected results of Wiktor Tomasik’s Qwen experiments, 19 November through 1 December 2026. A row is deliberately small enough to inspect. Some are direct records of a generated answer or a numerical state exchange. Others come from a completed scientific reduction, such as the color-pair cosines calculated from stored tensors. The distinction matters when deciding what the published checks establish.

## Run the checks

Python 3.10+ and the standard library are sufficient for the evidence check. The program resolves its data relative to itself and can be run from any working directory.

```sh
python docs/studies/verify.py
```

For the tensor implementation of the original single-read memory, run the following command in an environment with PyTorch. The two artificial inputs test a mathematical property of the architecture independently of the Qwen data. No checkpoint is downloaded.

```sh
python docs/studies/return_kernel.py
```

For a live rerun of an earlier published Qwen experiment, use the [model runner, requirements and configurations](../november/REPRODUCE.md). These studies extend that original release. The evidence check recalculates the reported contrasts from archived records. End-to-end regeneration of the later trajectories requires the original training histories, intervened activations and relevant checkpoints as well as a compatible model environment. The compact edition does not contain all those inputs.

## What is in the tables?

| Study and source date | Source unit → published record | How to read the values |
| --- | --- | --- |
| Relation repair, 19 Nov | Eight synthetic scene families on 8B, two assignments in two wordings, authored text and the position edit → [32 rows](data/role-errors.jsonl). Workshop and recipe include [eight fuller cases](data/role-text.jsonl). | Lower error counts are better. A null count marks a tied or unavailable score. The four direct workshop checks reuse the same two names. The general error-count contrast uses the two matched role questions. |
| Query compensation, 20 Nov | One selected 8B door fork and one wave fork → [all four possible actions after the first diagnostic episode](data/diagnosis.jsonl), plus [two enacted paths per case](data/door-and-wave.jsonl). | Each error array orders the four hypothesized faults in the same order as the operations. Accumulated errors incorporate the earlier observation. The exact local map is an experimenter’s comparison against known generated outcomes. |
| Learning, 23 Nov | Ten pairs × two sisters × four conditions × nine shared events → [720 individual judgments](data/sister-judgments.jsonl). | `susp` is the recorded suspicious-minus-alternative answer margin, `chose_susp` the binary judgment. Match sisters on family, scene and event index before taking absolute gaps. The first place differed by design and is excluded here. |
| Evidence sensitivity, 27 Nov | The same four-place design in a new 80-life experiment → [720 measured events](data/evidence-sensitivity.jsonl). | `third_read_deltas` gives the change in the model's answer margin when each available third observation followed its first two. Each event contributes its mean absolute movement. The fitted openness estimate came from an earlier study. |
| Library fork, 27–28 Nov | One Felt-weighted original trajectory and its matched rerun, pair 3 sister 1, event 9 → [two readings](data/library.jsonl). | `R` denotes reading the earlier office account. The two remaining situations in this final place occur before any further training. |
| Native return, 29–30 Nov | Four natural middle-record reconstructions with later word probes → [one row per reconstruction](data/source-cuts.jsonl). Four founder–sister readers over two further nights → [64 ledger episodes](data/ledger.jsonl). | `delta` is the change in the reconstructed middle trace under the source cut. `replay_drift` compares reconstruction with original. The ledger’s `preferred` is Qwen’s menu preference and `move` the action actually enacted. `forced` records scheduled actions. `forecast` precedes independent revelation. |
| Action-dependent memory addresses, 1 Dec | Four readers × two checkpoint stages × three scenes × two branches/actions → [48 signed alignments](data/seal-directions.jsonl), [24 packets of binding and presence answers](data/seal-answers.jsonl) and [96 question-by-presentation records](data/answer-form.jsonl). | The external orientation conditions on the known alternatives, color assignments and checkpoint stage. `correct` stores signs of individual binding margins under both assignments. `both` is the count correct under both assignments, out of two action questions. An absent color rejected is counted separately from a present color endorsed. The answer-form table selects only hidden encounters and directly listed action–color sentences. |
| State and role exchange, 1 Dec | [Five own-reader exact-ID calibrations](data/prefix.jsonl) and [24 sister-reader comparisons](data/sister-transfers.jsonl). [Generated rehearsal continuations](data/rehearsal.jsonl) retain complete token IDs from this bounded generation. | In a calibration, the top token after transfer is compared with the opposite history’s choice in that reader. “Past” includes all earlier prompt and generated positions, “last” the final position, and “all” both. The sister study instead uses the other reader’s discovered prefix and interaction direction. These files deliberately use separate keys. |
| Relationship through learning, 1 Dec | Two readers, three checkpoints and repeated questions → [six sets of notes and margins](data/prospective-notes.jsonl), [120 feedback rows in five modes](data/source-allocation.jsonl). | Each row contains four conditions crossing two first histories with two later details. The signed interaction is the first minus the second minus the third plus the fourth. Allocation is a fraction before conversion to percentage points. The forced-source gap is in nats per target token. The 24 native comparisons share readers, worlds and checkpoint ancestry. |

## Where the records came from

The [source manifest](sources.json) identifies the original result files by scientific group, filename, byte length and SHA-256 digest. The file names prefixed with `e82`, `e90` and `fork` correspond to original life logs, not summaries. The full prefix records come from the five per-reader calibrations, with source token IDs taken from the relevant exchange packet. The paired diagnosis minima and inferred actions are recomputed from the archived error arrays. Seal orientation uses previously computed tensor cosines. The study pages identify which findings were exploratory, which diagnoses were supplied by design and which runs share ancestry.

The [extractor](extract.py) records the exact field and case selection. With access to the matching original files, arrange them under the logical paths in the manifest and call it with that input directory and a new output directory. With the published tables, run the standard-library verifier directly.

```sh
python docs/studies/extract.py ORIGINAL_INPUT_DIRECTORY EMPTY_OUTPUT_DIRECTORY
```

Scientific outcomes from the November 29–December 1 sequence use Qwen3-8B revision `b968826d9c46dd6066d109eabc6255188de91218` with bf16 eager model computations. The four initial late-series readers descend from two founder families. Native memory first enters at block 24. The exact-prefix intervention is at block 30. A life can be measured again, branched, or used to train a descendant. None of those operations increases the number of founder families.

[Study index](README.md) · [Earlier archive and reproducibility guide](../november/REPRODUCE.md)

