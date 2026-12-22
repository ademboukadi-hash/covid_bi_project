"""Chargement des données brutes."""
import pandas as pd
from config import PATH_DAILY, PATH_SUMMARY

def load_raw():
    return pd.read_csv(PATH_DAILY), pd.read_csv(PATH_SUMMARY)
