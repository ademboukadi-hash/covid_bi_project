"""Bilan Avant/Après et assertions qualité."""
import pandas as pd
from config import REF_DATE

def bilan(raw, clean):
    return pd.DataFrame({
        "Avant": [len(raw), raw.isna().sum().sum(), raw.duplicated(["country", "date"]).sum(), raw.country.nunique()],
        "Après": [len(clean), clean[raw.columns].isna().sum().sum(), clean.duplicated(["country", "date"]).sum(), clean.country.nunique()],
    }, index=["Lignes", "NA", "Doublons pays/date", "Pays distincts"])

def run_assertions(daily_raw, daily_all, daily_clean, daily_rej, summary_clean):
    assert daily_clean.duplicated(["country", "date"]).sum() == 0
    assert daily_clean.date.notna().all()
    assert (daily_clean.date <= REF_DATE).all()
    assert not daily_clean.flag_aggregate.any()
    assert len(daily_clean) + len(daily_rej) == len(daily_all), "perte de lignes non tracée"
    assert len(daily_all) == len(daily_raw)
    assert summary_clean.country.is_unique
    print("Assertions OK")
