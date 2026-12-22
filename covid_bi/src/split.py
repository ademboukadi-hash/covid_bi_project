"""Séparation données propres / quarantaine."""
from src.logger import log

def split_clean_quarantine(df, critical=("flag_date_missing", "flag_date_future")):
    df = df.copy()
    for c in critical:
        if c in df:
            df.loc[df[c] & df["reject_reason"].isna(), "reject_reason"] = c
    if "flag_aggregate" in df:
        df.loc[df.flag_aggregate & df.reject_reason.isna(), "reject_reason"] = "ligne_agregee"
    bad = df["reject_reason"].notna()
    log("quarantaine", "lignes rejetées", bad.sum(), "toutes")
    return df[~bad].copy(), df[bad].copy()
