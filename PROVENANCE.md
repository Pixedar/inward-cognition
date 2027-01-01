# Dated source and evidence

Creator: **Wiktor Tomasik** (ORCID [0009-0006-0499-7946](https://orcid.org/0009-0006-0499-7946)). Experiments began 4–5 November 2026. The companion comparison identifies the 3 November 2026 [signed external-reader edition](https://github.com/Pixedar/self-modeling-observer/tree/study-2026-11-03) separately.

The signed edition tag and `PUBLICATION_RECORD.json` identify this release. The record contains SHA-256 checksums of the release files, the numerical deposit archive, and the original experiment records through the evidence manifest. GitHub's public release date records when this edition was shared. These records establish a dated public artifact and a verifiable link to its author. Priority relative to independent work requires separate evidence.

To verify the manifest signature from the `study-2026-11-05` tag checkout, using OpenSSH and a shell with byte-preserving input:

```sh
ssh-keygen -Y verify -f PUBLICATION_ALLOWED_SIGNERS -I pixedar@gmail.com \
  -n file -s PUBLICATION_RECORD.json.sig < PUBLICATION_RECORD.json
```

Compare the published archive checksum with `deposit_archive.sha256` in the signed record. See [evidence fields and run mapping](EVIDENCE.md) for what is inside. The dataset DOI is [10.5281/zenodo.23989888](https://doi.org/10.5281/zenodo.23989888).

The companion OpenTimestamps receipt `PUBLICATION_RECORD.json.ots` commits to the manifest digest. It now contains Bitcoin attestations; the earliest is block 974,719 (5 November 2026, 22:08 UTC). It can be checked at opentimestamps.org or with `ots verify`.

The 14B reversal follow-up is identified by the separately signed `reversal-2026-11-05` tag and [follow-up record](followups/reversal-record.json). The initial DOI archive remains byte-for-byte the same.

## Dated public records

- 5 November 2026, 21:50 UTC: GitHub release `study-2026-11-05` with `jspace-internal-mirror-measurements.zip` (SHA-256 2fcd8a4ce4288d2f596185dab725413e45fa9215a7024a7ffb1a719225087495) and the signed tag of the same name.
- 5 November 2026, 22:08 UTC: Bitcoin block 974,719 anchors the digest of `PUBLICATION_RECORD.json` (OpenTimestamps receipt `PUBLICATION_RECORD.json.ots`).
- 5 November 2026, 22:06 UTC: signed tag `reversal-2026-11-05`.
- 8 November 2026, 21:43 UTC: GitHub release `study-2026-11-08` with `jspace-internal-mirror-measurements-2026-11-08.zip` (SHA-256 944cd94189b089d7a07572a00c7a7885a75ebfc85413e43f1c1bf03b5d5d57e8) and the signed tag of the same name.
- 6 December 2026: signed tag `study-2026-12-06` and the December record described below.
- 6 December 2026, 17:59 UTC: Bitcoin block 979,040 anchors the December record and the December measurement archive through their OpenTimestamps receipts (`evidence/2026-12-06/source-records.json.ots` and the receipt attached to the release).
- 6 December 2026, 20:30 UTC: Software Heritage archived this repository, snapshot `swh:1:snp:639366f5a0ba199ad71fbf130cf21d9c6d52649d`.
- 15 December 2026: Zenodo publishes the companion dataset, [10.5281/zenodo.23989888](https://doi.org/10.5281/zenodo.23989888).
- 15 December 2026, 16:58 UTC: Bitcoin block 980,298 anchors the first draft of a preprint in preparation. Its OpenTimestamps receipt is kept with the draft until the draft is published.
- 15–16 December 2026: signed evidence editions behind the article’s annotations, `evidence/2026-11-07`, `2026-11-15`, `2026-11-16`, `2026-11-25` and `2026-11-28`, each with a `check.py`.
- 27 December 2026, 12:07 UTC: Bitcoin block 981,830 anchors two signed private records (sealed 11:39 and 11:42 UTC) with the forecasts, the scripts and the first group of the study *Same thoughts, different futures*. The second group was run from 12:49 UTC. A third record, sealed that evening, holds all its source files. The hashes are in `evidence/2026-12-27/source-records.json`.
- 27 December 2026, 19:01 UTC: Zenodo publishes the 27 December edition of the dataset, [10.5281/zenodo.25695405](https://doi.org/10.5281/zenodo.25695405), with the study, its tables and forecasts and the earlier editions.
- 27 December 2026, 19:07 UTC: a further signed record of results not yet published is sealed. SHA-256 of its manifest: `ee56465c441363b745dcb337a99e338e347ed602d642893c565622a0cad7ec65`, submitted to OpenTimestamps the same evening. The record will be released with those results.
- 29 December 2026, 13:12 and 22:37 UTC, and 31 December 2026, 13:52 UTC: three further signed records of results not yet published are sealed. SHA-256 of their manifests: `df46ac20c24a21c9337e55f6015ba917833cfb38dff537ccc7d52a6ee27a14c2`, `6573f62a6a6b8ea4554c83ca5a0e1d94da63ec6f4e8fc19865ffc20c1f305d9e`, `bad58e87fe3727868a15d83fa38b9765d78a68ad41aac6ba51d7d63679e1c14d`, submitted to OpenTimestamps the same days. The records will be released with those results.
- 1 January 2027, 18:37 UTC: a further signed record of results not yet published is sealed. SHA-256 of its manifest: `58ad6f97c09d947bd0c78763d33bd20b2f3908d7ec70bbc190814238c569df8e`, submitted to OpenTimestamps the same evening. The record will be released with those results.
- Hugging Face records the measurements dataset `jspace-internal-mirror-evidence` from 5 November 2026.
- The earlier attention-reader study, from 13 October 2026, is dated in the [self-modeling-observer provenance](https://github.com/Pixedar/self-modeling-observer/blob/main/PROVENANCE.md).

## 6 December 2026 edition

The signed tag `study-2026-12-06` and the signed record [`evidence/2026-12-06/source-records.json`](evidence/2026-12-06/source-records.json) identify this edition. The record lists the SHA-256 of every file in the tagged commit, as git stores it (`git show study-2026-12-06:<path>`), and of the measurement archive attached to the [release](https://github.com/Pixedar/inward-cognition/releases/tag/study-2026-12-06). The same archive is deposited as a new version of the Zenodo dataset above.

The record is signed with the SSH key in `PUBLICATION_ALLOWED_SIGNERS` (`source-records.json.sig`), the same key that signs the commits and tags of this repository. `source-records.json.ots` is its OpenTimestamps receipt. To verify the signature from the tag checkout:

```sh
ssh-keygen -Y verify -f PUBLICATION_ALLOWED_SIGNERS -I pixedar@gmail.com \
  -n file -s evidence/2026-12-06/source-records.json.sig < evidence/2026-12-06/source-records.json
```

## 8 November 2026 edition

The [signed edition tag](https://github.com/Pixedar/inward-cognition/tree/study-2026-11-08) and [signed source record](evidence/2026-11-08/source-records.json) identify the selected runs, exported tables and source hashes. The [separately versioned archive](https://github.com/Pixedar/inward-cognition/releases/download/study-2026-11-08/jspace-internal-mirror-measurements-2026-11-08.zip) is for review and deposit. Its checksum is recorded in the [publication record](followups/2026-11-08/PUBLICATION.json). The prior archive and its reserved DOI refer to the initial edition.
