"""Simulated confirmation batches at the recipe chosen from the notebook's optimum (rounded to practical values).
SIMULATED with the same hidden process as the main experiment, different random seed."""
import numpy as np, pandas as pd
from generate_doe_data import FACTORS, measure
RECIPE = {"MPC_pct": 4.7, "DateSyrup_pct": 10.5, "Stabiliser_pct": 0.30}
rng = np.random.default_rng(2026)
x = [(RECIPE[k] - FACTORS[k][0]) / FACTORS[k][1] for k in FACTORS]
rows = []
for i in range(1, 4):
    v, s, a = measure(*x, rng)
    rows.append(dict(Run=i, **RECIPE, Viscosity_Pa_s=round(v, 3), Syneresis_pct=round(s, 2), Acceptability=round(a, 2)))
pd.DataFrame(rows).to_csv("data/confirmation_runs.csv", index=False)
print(pd.DataFrame(rows).to_string(index=False))
