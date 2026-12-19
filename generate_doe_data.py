"""
Simulated response-surface experiment for a functional dairy dessert (milk protein concentrate + date syrup).

Everything here is SIMULATED. The 'true' response functions below are illustrative assumptions made up for teaching;
they are NOT results from a real formulation study. The notebook never sees these functions: it only sees the noisy
measurements and must recover the surface by fitting a model, exactly as in a real experiment.

Design: rotatable CENTRAL COMPOSITE DESIGN (CCD) with 3 factors = 8 factorial + 6 axial + 6 centre = 20 runs.
"""
import itertools
import numpy as np
import pandas as pd

SEED = 7
rng = np.random.default_rng(SEED)

# natural units: centre and step (one coded unit)
FACTORS = {
    "MPC_pct":        (4.00, 1.00),   # milk protein concentrate, % w/w
    "DateSyrup_pct":  (10.0, 2.00),   # date syrup, % w/w
    "Stabiliser_pct": (0.30, 0.10),   # stabiliser (gum/starch blend), % w/w
}
ALPHA = (2 ** 3) ** 0.25  # 1.682 for a rotatable CCD with 3 factors

def true_responses(x1, x2, x3):
    """Hidden 'true' surfaces (coded units). Illustrative only."""
    visc = 1.60 + 0.42 * x1 + 0.10 * x2 + 0.30 * x3 + 0.08 * x1 * x3 + 0.05 * x1**2 - 0.04 * x2**2 + 0.03 * x3**2
    syn = 3.00 - 0.90 * x1 + 0.35 * x2 - 0.70 * x3 + 0.18 * x1 * x2 + 0.25 * x1**2 + 0.10 * x2**2 + 0.20 * x3**2
    acc = 7.10 + 0.15 * x1 + 0.55 * x2 - 0.20 * x3 - 0.50 * x2**2 - 0.35 * x3**2 - 0.15 * x1**2 - 0.12 * x2 * x3
    return visc, syn, acc

SIGMA = dict(visc=0.06, syn=0.18, acc=0.22)

def measure(x1, x2, x3, rng):
    v, s, a = true_responses(x1, x2, x3)
    return (v + rng.normal(0, SIGMA["visc"]), max(s + rng.normal(0, SIGMA["syn"]), 0.1),
            float(np.clip(a + rng.normal(0, SIGMA["acc"]), 1, 9)))

def to_natural(x1, x2, x3):
    return tuple(FACTORS[k][0] + FACTORS[k][1] * x for k, x in zip(FACTORS, (x1, x2, x3)))

def build_design():
    fact = [list(p) for p in itertools.product([-1, 1], repeat=3)]
    axial = []
    for i in range(3):
        for s in (-ALPHA, ALPHA):
            v = [0.0, 0.0, 0.0]; v[i] = s; axial.append(v)
    centre = [[0.0, 0.0, 0.0]] * 6
    pts = np.array(fact + axial + centre)
    return pts

if __name__ == "__main__":
    pts = build_design()
    order = rng.permutation(len(pts)) + 1           # randomised run order
    rows = []
    for std, (p, run) in enumerate(zip(pts, order), start=1):
        v, s, a = measure(*p, rng)
        n = to_natural(*p)
        rows.append(dict(Std_Order=std, Run_Order=int(run), MPC_pct=round(n[0], 3), DateSyrup_pct=round(n[1], 3),
                         Stabiliser_pct=round(n[2], 4), Viscosity_Pa_s=round(v, 3), Syneresis_pct=round(s, 2), Acceptability=round(a, 2)))
    df = pd.DataFrame(rows).sort_values("Run_Order").reset_index(drop=True)
    df.to_csv("data/dessert_doe_runs.csv", index=False)
    print(df.to_string(index=False))
