# Same thoughts, different futures: measurements, 27 December 2026

Wiktor Tomasik · ORCID [0009-0006-0499-7946](https://orcid.org/0009-0006-0499-7946) · tables, forecasts and checks behind [the study](../../docs/studies/same-thoughts-different-futures.md)

A *reader* is Qwen3-8B with a small low-rank addition of its own (rank 4, in the upper 18 of 36 layers), trained so that it leans towards some explanations of ambiguous everyday scenes and away from others. The addition is stored as a product of two tables. A *copy* of a reader has other tables with the same product, so it computes the same function. All numbers called *own way* say how much of the reader's original leaning is in its answers on scenes the lesson did not mention: 1 as at the beginning, 0 gone, -1 the opposite. Rows of one reader are dependent.

| File | One row is | Reading guide |
| --- | --- | --- |
| `readers.csv` | one reader | Its leaning towards each of eight kinds of explanation, in log-odds against unmodified Qwen. Group 1 was run in the morning, group 2 after the forecasts and first results had been sealed. |
| `same_function.csv` | one comparison of a copy with its reader, sixteen readers together | How far weights and answers differ. The rotated copy shows what rounding alone does. |
| `one_lesson.csv` | one lesson of one copy | `state`: `never_told`, or `told` (the reader had learned a true description of itself, and scenes then brought its way of reading back to where it was). `limit`: how many times longer or shorter any direction of the two tables was allowed to become. `lesson`: `false` teaches the reader that it leans the opposite way, `true` that it leans the way it does, more strongly than it says so far. `says_*`: how much of its own way is in what it says of itself. `notices`: how much of a change made by scenes shows in what it then says of itself, untold. `forecast_change`: the change calculated from first derivatives before the lesson. `weights_changed_share`: size of the change of the product. `invariant_left_share`: how much of the change of the two tables is left in A Aᵀ − Bᵀ B, which ideal small steps would leave alone. |
| `random_copies.csv` | one reader and limit | Calculated effect of the false lesson on 256 copies drawn at random. |
| `six_evenings.csv` | one reader, copy and evening | Every evening the copy learned the truth of that day about itself, or word for word what the reader as trained had been told. Group 1, never told. |
| `first_lesson_tells.csv` | one reader and copy | What a first small true lesson did, and the calculated effect of a false lesson before and after it. |
| `fading_forecast.csv`, `fading_lessons.csv` | one reader, copy and night | Every night both tables fade by a tenth, then the smallest change brings back exactly the same product. Calculated effects, and two real lessons after night 40. |

The model was `Qwen/Qwen3-8B` at revision `b968826d9c46dd6066d109eabc6255188de91218`. The tables hold no generated text, no weights and no hidden states.

- `python evidence/2026-12-27/check.py` recomputes the numbers in the study (standard library only).
- `python evidence/2026-12-27/demo.py` shows the principle on a small network in one second (needs NumPy).
- [FORECASTS.md](FORECASTS.md) holds the forecasts as written before the results, with what came of each, including those that failed.
- `copies_core.py` is the part of the experiment code that makes the copies and teaches the lessons, for reading.

`source-records.json` lists the hashes of the tables and of the raw result files and scripts they come from. `source-records.json.sig` is my OpenSSH signature of it. The raw files are part of a private record whose fingerprint is anchored in Bitcoin block 981,830 (27 December 2026, 12:07 UTC; first group, code and forecasts) and in a second record made that evening (everything).
