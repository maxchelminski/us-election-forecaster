# US Pre-Election Forecaster

A strictly pre-election (`Jan–Oct`, zero November/December leakage) econophysics model for forecasting US national incumbent margins and Electoral College outcomes. This project was originally explored as a tangential experiment inside [manifold-of-state](https://github.com/maxchelminski/manifold-of-state) and spun out here so both repositories stay focused.

## What it does

The national model is an expanding-window, equal-weight orthogonal Student-t ensemble combining three distinct channels of pre-election information:

- **Citizen attitude:** University of Michigan Index of Consumer Sentiment (`UMCSENT`)
- **Material strain:** BLS labor-duration gap (`uempmean` vs. headline `UNRATE`), CPI, and retail gas prices
- **Media & uncertainty:** FRBSF 24-newspaper sentiment and Baker–Bloom–Davis daily Economic Policy Uncertainty (`EPU`)

On top of the national popular-vote forecast, `deploy_2028.py` adds official **1976–2024 51-unit state presidential margins** (MEDSL + 2024 county rollup) and runs a **10,000-draw hierarchical Student-t Electoral College Monte Carlo** (`ρ_region = 0.35`, `σ_state = 2.8 pp`, `df = 8`) with horizon-aware uncertainty inflation `σ_eff = √(σ_loo² + (0.22 · m)²)`.

## Key backtest results

- **2008–2024 (9 cycles, strict `<= October`):** `AUC = 1.000`, `RMSE = 4.28 pp`
- **1996–2024 (15 cycles):** `Spearman = +0.621 (p = 0.013)`, `perm_p_rmse = 0.009`, `RMSE = 4.29 pp`
- **1996–2024 Electoral College backtest (prior-cycle state leans only):** in 2024, predicted `258 EV` (actual `226 EV`, `P(EC) = 0.452`, flagging a `19.4%` split risk)

These results come from a small number of election cycles (`n = 15–27`). Predictive intervals remain wide (`±4–5 pp` right before Election Day, wider months out), so the right way to read the output is as a calibrated probability distribution over outcomes rather than a call on a razor-thin toss-up.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt

# Live or historical Forecast Card (swap year for 2008..2026)
.venv\Scripts\python -m election_forecaster.preelection --as-of 2026

# Export 2028 Electoral College forecast JSON for the static site
.venv\Scripts\python -m election_forecaster.deploy_2028 --export-json

# Lint, typecheck, and tests
.venv\Scripts\ruff check election_forecaster tests
.venv\Scripts\pyright election_forecaster
.venv\Scripts\python -m unittest discover -s tests -v
```

## Hosting the 2028 dashboard

The `public/` folder (`public/index.html` + `public/data/us-election-2028.json`) is a zero-backend static site with interactive scenario sliders. You can serve it directly from GitHub Pages, Netlify, or Cloudflare Pages, and `.github/workflows/refresh-election-forecast.yml` refreshes the JSON monthly on the 15th.
