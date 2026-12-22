"""Étape C : fonctions de nettoyage BI. On signale (flags), on ne supprime/impute pas."""
import numpy as np, pandas as pd
from config import COUNTRY_MAP, AGGREGATES, REF_DATE
from src.logger import log

def standardize_country(df, mapping=COUNTRY_MAP):
    df = df.copy()
    df["country_raw"] = df["country"]
    df["country"] = df["country"].astype("string").str.strip().str.replace(r"\s+", " ", regex=True)
    changed = (df["country"] != df["country_raw"]) | df["country"].isin(mapping.keys())
    df["country"] = df["country"].replace(mapping)
    log("country", "strip + mapping validé", changed.sum(), "B07-B09, jointure")
    return df

def flag_aggregates(df):
    df = df.copy()
    df["flag_aggregate"] = df["country"].isin(AGGREGATES)
    log("agregats", "flag World/continents", df.flag_aggregate.sum(), "B07-B08")
    return df

def parse_dates(df, col="date"):
    df = df.copy()
    df["date_raw"] = df[col]
    df[col] = pd.to_datetime(df[col], errors="coerce")
    df["flag_date_missing"] = df[col].isna()
    df["flag_date_future"] = df[col] > REF_DATE
    log("date", "to_datetime coerce (NaT non imputées)", df.flag_date_missing.sum(), "B01")
    log("date", "date future", df.flag_date_future.sum(), "B01")
    return df

def flag_negative_daily(df):
    df = df.copy()
    df["flag_neg_daily_cases"] = df["daily_new_cases"] < 0
    df["flag_neg_daily_deaths"] = df["daily_new_deaths"] < 0
    log("negatifs", "daily_new_cases<0", df.flag_neg_daily_cases.sum(), "B15")
    log("negatifs", "daily_new_deaths<0", df.flag_neg_daily_deaths.sum(), "B15")
    return df

def flag_cumulative_decrease(df):
    df = df.sort_values(["country", "date"]).copy()
    for c, f in [("cumulative_total_cases", "flag_cum_cases_drop"),
                 ("cumulative_total_deaths", "flag_cum_deaths_drop")]:
        df[f] = df.groupby("country")[c].diff() < 0
        log("cumul", f"{c} décroissant", df[f].sum(), "B01, B04")
    return df

def handle_duplicates(df, key=("country", "date")):
    df = df.copy()
    dup = df.duplicated(subset=list(key), keep="last")
    df["reject_reason"] = np.where(dup, "doublon_cle_metier", None)
    log("doublons", f"doublon sur {key}, garde la dernière", dup.sum(), "B01, B02")
    return df

def flag_domain_daily(df):
    df = df.copy()
    df["flag_deaths_gt_cases"] = df["cumulative_total_deaths"] > df["cumulative_total_cases"]
    log("domaine", "décès > cas (daily)", df.flag_deaths_gt_cases.sum(), "B04")
    return df

def flag_domain_summary(df):
    df = df.copy()
    df["flag_pop_invalid"] = df["population"].isna() | (df["population"] <= 0)
    df["flag_deaths_gt_cases"] = df["total_deaths"] > df["total_confirmed"]
    df["flag_recovered_gt_cases"] = df["total_recovered"] > df["total_confirmed"]
    df["flag_tests_lt_cases"] = df["total_tests"] < df["total_confirmed"]
    for f in ["flag_pop_invalid", "flag_deaths_gt_cases", "flag_recovered_gt_cases", "flag_tests_lt_cases"]:
        log("domaine", f, df[f].sum(), "B04-B13")
    return df
