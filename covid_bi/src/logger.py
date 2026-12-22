"""Journal de transformation partagé par tous les modules."""
import pandas as pd
LOG = []

def log(etape, regle, n_lignes, besoin):
    LOG.append({"etape": etape, "regle": regle, "lignes_concernees": int(n_lignes), "besoin": besoin})

def get_log():
    return pd.DataFrame(LOG)
