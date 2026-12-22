# Macroeconomic productivity gains from Artificial Intelligence in G7 economies (Filippucci, Gal, Laengle and Schief, 2025): code written from the paper

OECD Artificial Intelligence Papers No. 41, June 2025. The authors published no code. The OECD posts a spreadsheet with the results behind the
main output; it is used only as a comparison. This folder holds Python code, written from the paper, for the US row of its Table 2
(AI's contribution to annual labour productivity growth over the next decade: 0.41, 0.99 and 1.28 percentage points in
the slow, medium and rapid scenarios).

## Scripts (run in order from this folder, Python 3 with numpy, pandas, openpyxl and Pillow)

1. `python3 code/01_inputs.py` writes `out/sectors.csv`: for 43 sectors, value-added shares of the United States in
   2019 from the OECD Input-Output table (public administration and households as employers left out), and US
   exposures to AI (baseline and expanded) backed out of the OECD's posted file for the authors' 2024 paper.
2. `python3 code/02_speeds.py` reads Figure 9 of the paper by pixel (`inputs/figures/p22_img0.png`) and writes
   `out/figure9_read.csv` and `out/speeds.csv`: one logistic adoption speed per scenario (ceiling 80 percent).
3. `python3 code/03_table2_us.py` writes `out/table2_us_tier1.csv`; steps 1 to 6 each write their checks to `out/checks.txt` (step 1 starts the file): the rise in US
   adoption over ten years, the value-added-weighted exposure, the cumulative TFP gain (30 percent x exposure x rise),
   and the annual labour productivity growth under three readings of the annualisation, with two wrong variants.
   Optional arguments: workdir, sectors file, tag (to run another exposure file through the same chain).
4. `python3 code/04_exposure.py` computes the US exposures of the 43 sectors from public data (task labels of Eloundou and
   others, BLS employment by industry and occupation, the Census concordance of NAICS to ISIC), in eight variants (and a sensitivity
   of each), and keeps the one closest to the OECD's posted file. Writes `out/exposure43_variants.csv` and `out/exposure43_tier2.csv`.
5. `python3 code/03_table2_us.py . out/exposure43_tier2.csv tier2` runs step 3 again with the computed exposures and
   writes `out/table2_us_tier2.csv`.
6. `python3 code/05_variants.py` gives the US row under every exposure variant (`out/table2_us_variants.csv`).
7. `python3 test/check_exposure.py` computes the 43 exposures a second time by another route and compares.

The paper does not say how the ten-year gain becomes an annual one. All three readings are computed and reported side by side,
and none is chosen here (the files name the compound annual TFP rate times 1.5 "primary", from the plan). Settings are the constants at the top of each script (30 percent micro gain, factor 1.5,
ceiling 0.80, ten years, US current adoption 0.061).

## Inputs (`inputs/`, with `SOURCES.tsv`: address, date, sha256)

No input file is included except our map `sector_map.tsv`. Download the others and put them in `inputs/` under the names below.

- `SectoralProductivityGains_website.xlsx`: public, posted by the OECD on its topic page "Understanding the
  macroeconomic effects of artificial intelligence" (the page refuses scripts; download it in a browser). Not included here.
- `USA2019ttl.csv`, `IOTs_ReadMe.xlsx`: public, OECD National Input-Output Tables, 2025 edition, United States 2019,
  total flows (https://www.oecd.org/en/data/datasets/input-output-tables.html).
- `eloundou/full_labelset.tsv`: public, https://github.com/openai/GPTs-are-GPTs (data folder).
- `oews/nat3d_M<year>_dl.xlsx`: public, BLS Occupational Employment and Wage Statistics, national by 3-digit industry, May
  2019, 2021, 2022 and 2023 (https://www.bls.gov/oes/special-requests/oesm21in4.zip and the other years).
- `census/`: public, the Census tables 2017 NAICS to ISIC Rev. 4 and 2022 NAICS to 2017 NAICS
  (https://www.census.gov/naics/concordances/).
- `sector_map.tsv`: included, our map from the 43 sector labels to the 50 OECD industries.
- `figures/p22_img0.png`: Figure 9 of the paper, extracted from its PDF. It is the authors' figure and is not included here;
  `figures/README.txt` says what to save. Only `code/02_speeds.py` reads it, and its result is already in `out/speeds.csv`.

Every choice the paper does not settle is in `out/choices.tsv`; every comparison with the paper is in `out/checks.txt`.

## Not done here

Current adoption (6.1 percent) and the adoption speeds are taken as printed (Table B.4 and Figure 9), not rebuilt from the
surveys. The other six countries of Table 2 are not built. The report of the improvement is [`../IMPROVEMENT-REPORT.md`](../IMPROVEMENT-REPORT.md).
