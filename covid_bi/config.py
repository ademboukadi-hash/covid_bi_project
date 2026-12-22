"""Configuration centrale : chemins, date de référence, tables de référence."""
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).parent
RAW_DIR, CLEAN_DIR = ROOT / "data" / "raw", ROOT / "data" / "clean"
PATH_DAILY = RAW_DIR / "worldometer_coronavirus_daily_data.csv"
PATH_SUMMARY = RAW_DIR / "worldometer_coronavirus_summary_data.csv"

REF_DATE = pd.Timestamp("2026-12-07")   # pour détecter les dates futures

# À compléter après l'audit et à faire valider
COUNTRY_MAP = {"USA": "United States", "UK": "United Kingdom", "S. Korea": "South Korea",
               "UAE": "United Arab Emirates", "Czechia": "Czech Republic"}
AGGREGATES = {"World", "Europe", "Asia", "Africa", "North America", "South America", "Oceania"}
