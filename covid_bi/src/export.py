"""Export prêt pour Power BI."""
import pandas as pd
from config import CLEAN_DIR
from src.logger import get_log

def export_all(daily_clean, summary_clean, daily_rej, summary_rej):
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    daily_clean.to_csv(CLEAN_DIR / "daily_clean.csv", index=False)
    summary_clean.to_csv(CLEAN_DIR / "summary_clean.csv", index=False)
    pd.concat([daily_rej.assign(source="daily"), summary_rej.assign(source="summary")]).to_csv(
        CLEAN_DIR / "quarantaine.csv", index=False)
    get_log().to_csv(CLEAN_DIR / "journal_transformation.csv", index=False)
