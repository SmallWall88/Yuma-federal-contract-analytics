# Yuma Federal Contract Awards — Power BI

**Bernardo Murillo · Mesa Community College · coursework recovered from Fall 2025 archives**

Reconstruct net federal action obligations by fiscal year for prime-contract transactions performed in Yuma County, Arizona (FIPS 04027), FY2020–2024. The original Power BI report includes five pages, including Overview, Contracting & Inclusion and Vendor Profile. The archived exports include other counties; filter explicitly. Transaction obligations may be negative; they are not spending disbursements or award lifetime totals. No subaward analysis is claimed.

## Recomputed findings

Across 287,555 archived export rows, 17,224 unique prime-contract transactions match Yuma County by place-of-performance FIPS. Their net action obligations sum to $593,697,877.63 for FY2020–2024. The 2020 file loses the leading zero in the county code, so the filter normalizes to five digits. This is coverage of the archived exports, not a claim of exhaustive federal spending.

## Evidence

- [Recomputed summary](evidence/summary.json)

![Recomputed aggregate visualization](evidence/analysis.png)

- [Original workbook/report inventory](evidence/workbook-inventory.json)

The original source artifacts stay in the private semester backup. This repository contains an independently recomputed aggregate analysis, not a replacement Tableau/Power BI file. Desktop rendering, interactions, refresh and original calculations have not been retested. Review dataset and course permissions before making derived results public.

## Reproduce locally

Python 3.11+; run from this directory in PowerShell:

```powershell
python -m pip install -r requirements.txt
python scripts/prepare_data.py "C:\path\to\Fall Semester 2025.zip"
python scripts/analyze.py --archive "C:\path\to\Fall Semester 2025.zip"
python scripts/verify.py
```

The preparation script extracts only named original artifacts from your private archive into ignored directories. Open recovered original workbook/report files in private/ using the appropriate Desktop application; repoint the data source to the recovered files if necessary. Do not commit packaged files without inspecting embedded data.

## Verification and provenance

The original academic work was Bernardo Murillo's. ChatGPT prepared a new independent Python analysis, aggregate figure, documentation and reproducibility check. Original notebooks and their outputs are excluded when they contain raw records or local paths. The checks compare the rerun with captured aggregate results; they do not prove that the original visuals or measures were correct. No code license selected.

The Python analysis and aggregate comparison were rerun successfully during packaging (Python 3.11+, pandas 2.2.3, Matplotlib 3.10.8).
