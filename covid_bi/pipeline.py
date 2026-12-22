"""Orchestration : enchaîne les modules."""
from src.loader import load_raw
from src import cleaning as C, kpis as K
from src.split import split_clean_quarantine
from src.validate import bilan, run_assertions
from src.export import export_all
from src.logger import get_log

def run():
    daily_raw, summary_raw = load_raw()
    daily = (daily_raw.pipe(C.standardize_country).pipe(C.flag_aggregates).pipe(C.parse_dates)
             .pipe(C.flag_negative_daily).pipe(C.flag_cumulative_decrease)
             .pipe(C.handle_duplicates).pipe(C.flag_domain_daily).pipe(K.add_kpis_daily))
    summary = (summary_raw.pipe(C.standardize_country).pipe(C.flag_aggregates)
               .pipe(C.handle_duplicates, key=("country",)).pipe(C.flag_domain_summary)
               .pipe(K.add_kpis_summary))
    d_clean, d_rej = split_clean_quarantine(daily)
    s_clean, s_rej = split_clean_quarantine(summary, critical=())
    print(bilan(daily_raw, d_clean))
    run_assertions(daily_raw, daily, d_clean, d_rej, s_clean)
    export_all(d_clean, s_clean, d_rej, s_rej)
    return get_log()

if __name__ == "__main__":
    print(run())
