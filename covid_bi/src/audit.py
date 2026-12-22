"""Étape B : audit qualité AVANT toute transformation (lecture seule)."""
import pandas as pd
from config import REF_DATE

def audit(df, name, key=None):
    print(f"\n===== AUDIT {name} : {df.shape} =====")
    df.info()
    print(df.describe(include="all").T.head(20))
    na = pd.DataFrame({"na": df.isna().sum(), "na_%": (df.isna().mean() * 100).round(2)})
    print(na[na.na > 0])
    print("Doublons lignes entières :", df.duplicated().sum())
    if key:
        print(f"Doublons sur clé {key} :", df.duplicated(subset=key).sum())
    num = df.select_dtypes("number")
    print("Négatifs :\n", (num < 0).sum()[lambda s: s > 0])
    print("Skew :\n", num.skew().round(2))
    print("Kurtosis :\n", num.kurt().round(2))

def audit_countries(daily, summary):
    d, s = set(daily.country.dropna()), set(summary.country.dropna())
    print("Pays Daily absents de Summary :", sorted(d - s))
    print("Pays Summary absents de Daily :", sorted(s - d))

def audit_dates(daily):
    dt = pd.to_datetime(daily.date, errors="coerce")
    print("Dates invalides :", dt.isna().sum(), "| futures :", (dt > REF_DATE).sum())

def top_n(daily, col="daily_new_cases", n=10):
    return daily.nlargest(n, col)[["date", "country", col, "cumulative_total_cases"]]
