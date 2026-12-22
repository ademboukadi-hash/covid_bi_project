"""KPI en unités métier (%, par million). Aucune normalisation."""
from src.logger import log

def safe_div(a, b):
    return a / b.where(b > 0)

def add_kpis_summary(df):
    df = df.copy()
    df["kpi_letalite_pct"] = safe_div(df.total_deaths, df.total_confirmed) * 100
    df["kpi_cas_par_million"] = safe_div(df.total_confirmed, df.population) * 1e6
    df["kpi_deces_par_million"] = safe_div(df.total_deaths, df.population) * 1e6
    df["kpi_guerison_pct"] = safe_div(df.total_recovered, df.total_confirmed) * 100
    df["kpi_positivite_pct"] = safe_div(df.total_confirmed, df.total_tests) * 100
    log("kpi", "KPI summary (division sûre)", len(df), "B04-B12")
    return df

def add_kpis_daily(df):
    df = df.sort_values(["country", "date"]).copy()
    df["new_cases_ma7"] = df.groupby("country")["daily_new_cases"].transform(
        lambda s: s.rolling(7, min_periods=7).mean())
    log("kpi", "moyenne mobile 7 jours", len(df), "B03")
    return df
