# COVID-19 BI Project: ETL (Python) + Power BI

Business Intelligence project (5th year ING, DS & GL). Dataset: **COVID-19 World Dataset** (Kaggle, Worldometer).
Source: https://www.kaggle.com/datasets/josephassaker/covid19-global-dataset

## Approach (BI, not ML)
- Keep raw values, add `_raw` columns and `flag_*` columns instead of overwriting.
- No automatic imputation or deletion of NA, no clipping/winsorisation.
- No StandardScaler / MinMax / log / PCA, no one-hot or label encoding.
- Every correction follows an explicit business rule and is written to the transformation log.
- Rejected rows go to quarantine, never silently dropped.

## Project structure
```
covid_bi/
├── config.py          # paths, reference date, COUNTRY_MAP, AGGREGATES
├── pipeline.py        # runs the full ETL: run()
├── requirements.txt
├── data/raw/          # put the 2 Kaggle CSV files here
├── data/clean/        # outputs for Power BI
└── src/
    ├── loader.py      # load raw data
    ├── audit.py       # quality audit before any transformation
    ├── cleaning.py    # cleaning functions (flags, rules)
    ├── kpis.py        # KPIs in business units
    ├── split.py       # clean data vs quarantine
    ├── validate.py    # before/after table + assertions
    ├── export.py      # CSV export
    └── logger.py      # transformation log
```

## Input files (data/raw/)
- `worldometer_coronavirus_daily_data.csv`
- `worldometer_coronavirus_summary_data.csv`

## How to run
Local:
```
pip install -r requirements.txt
python pipeline.py
```
Google Colab:
```
%cd covid_bi
!pip install -q -r requirements.txt
from pipeline import run
log = run()
log
```
For the audit step:
```
from src.loader import load_raw
from src.audit import audit, audit_countries, audit_dates, top_n
d, s = load_raw()
audit(d, "DAILY", ["country", "date"]); audit(s, "SUMMARY", ["country"])
audit_countries(d, s); audit_dates(d); top_n(d)
```

## Before running: configure `config.py`
1. Fill `COUNTRY_MAP` with the country name variants found by the audit (get it validated).
2. Check `AGGREGATES` (World, continents) against your data.
3. Set `REF_DATE` (used to detect future dates).

## Outputs (data/clean/)
| File | Content |
|---|---|
| `daily_clean.csv` | Daily data, cleaned, with flags and 7-day moving average |
| `summary_clean.csv` | Country summary with KPIs |
| `quarantaine.csv` | Rejected rows with `reject_reason` |
| `journal_transformation.csv` | Every rule applied, rows affected, business need covered |

## KPIs (summary_clean.csv)
| Column | Formula | Unit |
|---|---|---|
| `kpi_letalite_pct` | total_deaths / total_confirmed × 100 | % |
| `kpi_cas_par_million` | total_confirmed / population × 1,000,000 | per million |
| `kpi_deces_par_million` | total_deaths / population × 1,000,000 | per million |
| `kpi_guerison_pct` | total_recovered / total_confirmed × 100 | % |
| `kpi_positivite_pct` | total_confirmed / total_tests × 100 | % |
| `new_cases_ma7` (daily) | 7-day rolling mean of daily_new_cases | volume |

Division by zero returns an empty value, never 0.

## Flags created
`flag_aggregate`, `flag_date_missing`, `flag_date_future`, `flag_neg_daily_cases`, `flag_neg_daily_deaths`,
`flag_cum_cases_drop`, `flag_cum_deaths_drop`, `flag_deaths_gt_cases`, `flag_pop_invalid`,
`flag_recovered_gt_cases`, `flag_tests_lt_cases`.

Flagged rows are kept in the clean files (they are facts, e.g. Worldometer count corrections) so Power BI
can filter them or show them on a data-quality page.

## Power BI
- Load `daily_clean.csv` and `summary_clean.csv`; create a relationship on `country` (many-to-one).
- Use `quarantaine.csv` and the flags for a "Data quality" page.
- Export the `.pbix` plus PDF/screenshots of every page.

## Deliverables (ZIP: ProjetBI_5ING_Nom1_Nom2.zip)
Executed Colab notebook (.ipynb), raw data (or Kaggle link) + clean files + quarantine, `.pbix` + PDF export.
