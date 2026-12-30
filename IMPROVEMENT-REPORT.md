# Improvement report: Macroeconomic productivity gains from Artificial Intelligence in G7 economies

| | |
|---|---|
| Study | Macroeconomic productivity gains from Artificial Intelligence in G7 economies |
| Authors | Francesco Filippucci, Peter Gal, Katharina Laengle and Matthias Schief, 2025 |
| Version used | OECD Artificial Intelligence Papers No. 41, June 2025, https://oecd.ai/en/ai-publications/macroeconomic-productivity-gains-from-artificial-intelligence-in-g7-economies |
| Census score before | 3 of 6: method described in detail; no code published; the OECD posts a spreadsheet with the results behind the main output (found on 21 December 2026, after our code was written) |
| Census score after | 6 of 6, by the ruling of the project lead of 22 December 2026 (5 of 6 before it, see section 4): code written by the census project starts from public raw data and gives the US row of Table 2 within 4 percent; marks "our code; adoption and speeds as printed" |
| Date | 18 December 2026 (searches, first part of the code); 21 December 2026 (second check, exposures from public data, this report) |
| Done by | Claude Opus 5.5 (searches, plan, steps 1 to 3) and Claude Opus 5.6 (second check, steps 4 to 6, report), under the census project's improvement protocol |
| Cost | 12.58 dollars at API list prices: 9.99 for the plan, code and checks of 18 December and 2.59 for the second check |

## 1. Summary
The paper projects how much AI adds to annual labour productivity growth in seven countries, and its authors published
no code or data. This work adds Python code for the US row of Table 2, from the tasks AI can speed up to the
growth rate, with sector exposures and weights computed from public data. The three values come out within 4 percent
of the printed ones (0.41, 0.99 and 1.28 percentage points), which moves the study from 3 to 6 of 6. The project lead ruled on 22 December 2026 that
assumptions of a study, here current adoption and its speeds, may be taken as printed when its data come from public raw files. The OECD also posts the
unrounded results for the United States. Ours are within 0.3 percent of them (section 4).

## 2. What the authors published
The paper, and a spreadsheet of results. The paper has no statement on data or code. Places searched on 18 December 2026:

- GitHub: five repository searches, nothing. The accounts found for two of the authors hold nothing on this paper. No
  account was found for the other two.
- OSF, Harvard Dataverse and Zenodo: no deposit for this paper.
- The publications page of one author: lists the paper, no data or code.
- The OECD publication page and openICPSR: not searched. These sites refused the script.

On 21 December 2026, after our code was written, the OECD topic page "Understanding the macroeconomic effects of artificial
intelligence" was found to list a spreadsheet, "G7 gains (XLSX, 13 KB)":
https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/macroeconomics-of-ai/G7Gains_website.xlsx. Its sheet says it holds
the data of Figure 12: the predicted average annual labour productivity growth due to AI over the next ten years, in percentage
points, for each of the seven countries and the three scenarios. It is a file of results. It has no code and none of the
inputs (sector exposures, weights, adoption speeds), so it does not replace the code. Its US values, unrounded, are 0.41225,
0.99253 and 1.27817, which round to the printed 0.41, 0.99 and 1.28. Because the authors published a file of results and no
code, the study stands at 3 of 6 as published and not at 2. The file is used here for one comparison (section 4). It is not
included in this repository.

The same topic page offers sector results for the US from the authors' 2024 paper ("Miracle or Myth?"). That file is
used here, in two ways: as one source of exposure, and as the yardstick for the exposure we compute.

## 3. What was improved
- `code/01_inputs.py` computes each sector's share of US value added in 2019 from the OECD input-output table, for 43
  sectors. It also recovers US exposure by sector from the OECD's file for the 2024 paper.
- `code/02_speeds.py` reads the 2034 adoption rates off Figure 9 and finds the one adoption speed per scenario that
  fits all seven countries.
- `code/03_table2_us.py` multiplies the 30 percent gain, the exposure and the rise in adoption, adds up the sectors and
  converts the result to annual labour productivity growth.
- `code/04_exposure.py` computes US exposure by sector from public data, following Annex A: task ratings, then
  occupations, then industries, then sectors.
- `code/05_variants.py` repeats the US row under every exposure variant.

## 4. How it was checked
The census project's agents ran every check. Steps 1 to 3 gave the same output on 18 and 21 December 2026.

**The US row of Table 2.** The paper leaves two things open that move the result: how a ten-year gain becomes an annual
one, and which US exposures were used. Every combination is shown. None is chosen here.

| Exposure | From ten years to one | Slow (0.41) | Medium (0.99) | Rapid (1.28) | Within 4 percent | Equal when rounded |
|---|---|---|---|---|---|---|
| OECD file, 2024 paper | Compound TFP rate, times 1.5 | 0.410 | 0.987 | 1.269 | 3 of 3 | 2 of 3 |
| OECD file, 2024 paper | TFP gain divided by 10, times 1.5 | 0.415 | 1.017 | 1.319 | 3 of 3 | 0 of 3 |
| OECD file, 2024 paper | Compound rate of 1.5 times the gain | 0.408 | 0.973 | 1.246 | 3 of 3 | 1 of 3 |
| Computed from public data | Compound TFP rate, times 1.5 | 0.413 | 0.992 | 1.275 | 3 of 3 | 3 of 3 |
| Computed from public data | TFP gain divided by 10, times 1.5 | 0.418 | 1.022 | 1.325 | 3 of 3 | 0 of 3 |
| Computed from public data | Compound rate of 1.5 times the gain | 0.410 | 0.978 | 1.252 | 3 of 3 | 1 of 3 |

**Against the OECD's spreadsheet of results.** The spreadsheet "G7 gains" (section 2) holds the unrounded US values. Next to them
are ours, computed from public data with the compound TFP rate times 1.5 (fourth row of the table above, here to five
decimals).

| Scenario | OECD spreadsheet | Ours | Gap |
|---|---|---|---|
| Slow | 0.41225 | 0.41251 | +0.06 percent |
| Medium | 0.99253 | 0.99193 | -0.06 percent |
| Rapid | 1.27817 | 1.27503 | -0.25 percent |

All three are within 0.3 percent, and all three round to the printed value. The comparison was made after the code was fixed,
and nothing was changed because of it.

**What each reading means for the score.** The census counts a result as matched within 4 percent.

- Match rule: all three values within 4 percent gives level 5 in all six rows. Asking for two of three gives the
  same. Asking for equal rounded digits is stricter than the census rule. It would give level 5 only in the fourth row
  if all three must agree, and also in the first row if two of three are enough. The other rows would be level 4.
- From ten years to one: level 5 under each of the three readings.
- Exposure: level 5 with either source.
- These readings were written before the ruling of 22 December 2026, when current adoption and the speeds, taken as printed, kept
  the study at level 5. Under the ruling every row that says level 5 is level 6.

**The other checks.**

- Computed exposure against the OECD file: passed. The mean gap over 43 sectors is 0.3 percentage points (baseline) and
  0.5 (expanded). The largest is 2.8 points, in fishing. The correlation is 0.999.
- The same exposures computed a second time by separate code: passed, equal in all 43 sectors.
- Share of value added in the five most exposed sectors: passed. Ours 25.4 percent, the paper "about one quarter" (PDF
  page 14).
- Mean US baseline exposure: passed. Ours 34.2 percent from the OECD file and 34.4 computed, against "around 35%" in the
  2024 paper (its PDF page 19).
- Current adoption read off Figure 9 against Table B.4 (PDF page 42): passed, within 0.15 points for seven countries.
- One speed per scenario for all seven countries: passed, within 0.01.
- Rise in adoption, rapid scenario (PDF page 20): passed within 1 point, not to the printed digit for Italy. Ours are
  56.6 points for the US and 42.2 for Italy. The paper prints 57 and 43. The speed read off the figure is probably
  slightly low, and it was not adjusted.
- Two wrong versions miss, as they should. Without sector weights the rapid value is 1.04 or 1.05. Without the factor
  1.5 it is 0.85.

**Where a check falls short.** The computed exposure was tried in eight variants (four BLS years, two rules for tasks
with no type), and the one closest to the OECD file was kept before Table 2 was run with it. So the two exposure
sources are not fully independent. All eight variants stay within 4 percent under the first two annual readings.
Under the third, the rapid value misses with the May 2019 file (1.223 and 1.220, 4.5 and 4.7 percent low).

## 5. What it does not do
- It covers the United States only. The other six countries of Table 2 are not built.
- It does not rebuild current adoption (6.1 percent) from the surveys, nor the adoption speeds from the source the paper
  cites. Both are taken from the paper.
- It does not test the 30 percent gain or the factor 1.5. Both are the paper's assumptions.
- A match shows that the arithmetic can be followed. It does not show that the projection is right.

## 6. Choices the paper does not state
All are in `out/choices.tsv`. The ones that matter most:

- From ten years to one: not stated. Three readings are reported (section 4). The 2024 paper says only that the
  ten-year TFP gain is annualised, and that 1.5 is applied to annual TFP growth (its PDF pages 29 and 11).
- US exposure: the paper prints none. Two sources are reported (section 4).
- BLS year: May 2021, the closest to the OECD file. The paper names no year.
- Occupations with no task rating: left out, 7.0 percent of employment. The other rule, using related occupations, is
  in `out/exposure43_variants.csv`.
- Farming and fishing: the BLS survey does not cover farms or fishing. The Census table then ties agriculture to
  forestry and farm support, and fishing to food manufacturing. Together they are under 1 percent of value added.
- Input-output table: the 2025 edition. The paper does not state its edition.

## 7. How to get the data
All inputs are public. `improved/inputs/SOURCES.tsv` gives addresses, dates and checksums. The repository holds no data.

- OECD sector results of the 2024 paper: the topic page named in section 2, in a browser (it refuses scripts).
- The OECD spreadsheet "G7 gains", used for the comparison in section 4 only: the address is in section 2. It is not needed to run the code.
- OECD input-output tables, 2025 edition: https://www.oecd.org/en/data/datasets/input-output-tables.html.
- Task ratings of Eloundou and others: https://github.com/openai/GPTs-are-GPTs, data folder.
- BLS employment by industry and occupation, May 2019, 2021, 2022 and 2023: https://www.bls.gov/oes/special-requests/oesm21in4.zip
  and the other years, in a browser.
- Census industry tables: https://www.census.gov/naics/concordances/.
- Figure 9: the image on PDF page 22 of the paper. It is the authors' figure and is not included here. Save it as
  `inputs/figures/p22_img0.png`, for example with PyMuPDF (`fitz.Pixmap(doc, doc[21].get_images()[0][0]).save(...)`); see
  `improved/inputs/figures/README.txt`. Only the first speeds step needs it, and its result is in `out/speeds.csv`.

## 8. How to run it
From the folder `improved/`. Python 3 with numpy, pandas, openpyxl and Pillow. Run with Python 3.11.11, numpy 1.26.4, pandas 2.2.3, openpyxl 3.1.5
and Pillow 11.0.0. Under one minute.

```
python3 code/01_inputs.py
python3 code/02_speeds.py
python3 code/03_table2_us.py
python3 code/04_exposure.py
python3 code/03_table2_us.py . out/exposure43_tier2.csv tier2
python3 code/05_variants.py
python3 test/check_exposure.py
```

In the output files "tier1" is the exposure from the OECD file and "tier2" the exposure computed from public data.

## 9. Files
- `README.md` (top): what this is, where to get the original materials, running.
- `improved/`: `README.md`; `code/`, five scripts; `test/`, the second computation of exposure and its result; `out/`, the results,
  the checks and the choices; `inputs/`, the list of sources (`SOURCES.tsv`), our map of sectors (`sector_map.tsv`) and a note on
  the one figure to save (`figures/README.txt`). The data files are not included,
  nor are two outputs that carry values of the OECD's file (`out/sectors.csv`, `out/exposure43_tier2.csv`): steps 1 and 4 write them.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 6 of 6, does not change.
