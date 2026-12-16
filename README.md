# 🧪 Formulation Optimisation with DoE and Response Surface Methodology (Python)

A complete **design of experiments (DoE)** and **response surface methodology (RSM)** workflow for a functional dairy dessert (milk protein concentrate + date syrup): a 20-run central composite design, quadratic models for three responses, residual diagnostics, response-surface maps, multi-response optimisation with desirability functions, and confirmation runs.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat&logo=scipy&logoColor=white)
![Data](https://img.shields.io/badge/data-simulated-C98A2B?style=flat)

👉 Open **`dessert_rsm_optimisation.ipynb`**; outputs and charts are saved in the notebook, so GitHub renders the full analysis.

## 💡 In plain words

A recipe has several "knobs" (protein, sweetener, stabiliser). Changing one at a time is slow and misses how the knobs interact. A **designed experiment** changes them together in a planned pattern, so 20 runs are enough to learn each knob's effect, the interactions and the curvature. A **response surface** is a fitted model that predicts any recipe without testing it, so we can search for the best compromise between viscosity, syneresis (whey separation) and sensory acceptability.

## 📈 Key results (simulated data)

| Step | Result |
|---|---|
| Design | Rotatable CCD, 3 factors (MPC 4 %, date syrup 10 %, stabiliser 0.30 % at the centre), 8 factorial + 6 star + 6 centre runs, randomised order |
| Models (reduced quadratic) | Viscosity R² 0.985 (predicted R² 0.951); syneresis R² 0.990 (0.972); acceptability R² 0.960 (0.877). Lack-of-fit not significant for all three (p = 0.17 to 0.67) |
| Optimum (desirability D = 0.89) | MPC 4.74 %, date syrup 10.49 %, stabiliser 0.30 %; predicted viscosity 1.90 Pa·s, syneresis 2.6 %, acceptability 7.4 |
| Confirmation (3 runs at 4.7 / 10.5 / 0.30) | 8 of 9 observations inside the 95 % prediction intervals; acceptability slightly lower than predicted (mean 7.06 vs 7.37) |

![Optimisation](figures/optimisation.png)

## 🔍 What the diagnostics showed (reported honestly)

- **Run-order trend in acceptability.** The residuals drift downward with run order (Spearman ρ = −0.53, p = 0.017). With three responses tested and no drift built into the simulation, chance is the most likely reason, but the notebook checks it: adding run order to the model shifts some coefficients, and the recommended recipe moves by only about 0.1 % MPC, 0.1 % date syrup and 0.015 % stabiliser.
- **One influential run** (a star point, Cook's distance 1.10) was checked: removing it keeps the same terms in the model.
- **The optimum sits at the edge of the viscosity window**, so a slightly more conservative recipe would add safety margin.

## 🧪 Method

1. **Design:** central composite design in coded units (−1.68 to +1.68), six centre replicates to estimate pure error.
2. **Models:** second-order polynomial per response, fitted by ordinary least squares written with NumPy (coefficients, p-values, R², adjusted and predicted R², lack of fit, adequate precision); backward elimination at p > 0.10 with hierarchy preserved.
3. **Diagnostics:** studentised residuals, normal probability plots, residuals vs run order, Cook's distance, leverage.
4. **Surfaces and optimisation:** contour maps, Derringer desirability functions (range, minimise, maximise) with a grid search, an overlay "sweet spot" plot and 95 % prediction intervals.
5. **Confirmation:** new batches at a practical recipe compared with the prediction intervals.

## ⚠️ About the data

Real formulation data is confidential, so the experiment is **simulated**. The three response surfaces and the noise are **illustrative assumptions made up for teaching**, not results of a real study; they are hidden from the notebook, which only sees the noisy measurements (`generate_doe_data.py` creates them with a fixed seed). The confirmation runs are also simulated. The desirability goals are assumed, the model is valid only inside the tested ranges, and sensory scores are simplified. My M.Sc. research developed a functional dairy dessert with milk protein concentrate and date syrup; this project re-implements the DoE/RSM method in Python.

## 📁 Repository layout

```
├── dessert_rsm_optimisation.ipynb   # the analysis (outputs included)
├── generate_doe_data.py             # builds the simulated experiment (fixed seed)
├── generate_confirmation.py         # simulated confirmation batches
├── requirements.txt
├── data/
│   ├── dessert_doe_runs.csv         # 20 design runs
│   └── confirmation_runs.csv        # 3 confirmation runs
└── figures/                         # charts used in this README
```

## ▶️ Run it (VS Code)

```
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
Open the notebook, select the `.venv` kernel and click **Run All**. To use your own experiment, save it as `data/dessert_doe_runs.csv` with the same columns and review the factor centres and the desirability goals.

## 👤 Author

**Zoha Shirazi** — Food Tech | QC (dairy production and food colorant manufacturing)
