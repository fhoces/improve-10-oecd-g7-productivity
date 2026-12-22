# Improvement of "Macroeconomic productivity gains from Artificial Intelligence in G7 economies" (Filippucci, Gal, Laengle and Schief)

OECD Artificial Intelligence Papers No. 41, June 2025.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the paper
by the census project, for the US row of its Table 2, from the tasks AI can speed up to the growth rate of labour productivity. Everything is
in `improved/`. It holds none of the authors' materials and no input data.

## Where to get the original materials

- **The paper**: https://oecd.ai/en/ai-publications/macroeconomic-productivity-gains-from-artificial-intelligence-in-g7-economies
  (doi 10.1787/a5319ab5-en). The authors published no code.
- **The OECD results spreadsheet "G7 gains"** (results behind the main output, used only for the comparison in section 4 of the report):
  https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/macroeconomics-of-ai/G7Gains_website.xlsx, listed on
  https://www.oecd.org/en/topics/policy-issues/productivity-and-long-term-growth/understanding-macro-effects-of-ai.html
- **US sector exposures of the authors' 2024 paper** (read by `code/01_inputs.py`): file "AI total factor productivity gains across sectors (US
  calibration)" on the same OECD page. The page refuses scripts: download it in a browser.
- **Figure 9 of the paper** (read by `code/02_speeds.py`): the image embedded in PDF page 22. See `improved/inputs/figures/README.txt`.
- **Public inputs**: OECD Input-Output Tables, 2025 edition (https://www.oecd.org/en/data/datasets/input-output-tables.html); task labels of
  Eloundou and others (https://github.com/openai/GPTs-are-GPTs, data folder); BLS OEWS industry files, May 2019, 2021, 2022 and 2023
  (https://www.bls.gov/oes/); Census concordances (https://www.census.gov/naics/concordances/). Addresses and checksums are in
  `improved/inputs/SOURCES.tsv`.

## Running

Python 3 with numpy, pandas, openpyxl and Pillow, from `improved/`, with the inputs above in `improved/inputs/`:

    python3 code/01_inputs.py
    python3 code/02_speeds.py
    python3 code/03_table2_us.py
    python3 code/04_exposure.py
    python3 code/03_table2_us.py . out/exposure43_tier2.csv tier2
    python3 code/05_variants.py
    python3 test/check_exposure.py     # second computation of the exposures

Under one minute. `improved/README.md` describes each script.
