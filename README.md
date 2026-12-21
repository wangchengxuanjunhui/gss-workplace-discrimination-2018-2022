# gss-workplace-discrimination-2018-2022

Analysis code and derived results for a repeated cross-sectional study of past-12-month workplace discrimination (race/ethnicity, gender, age) and functional health outcomes (any sickness absence; any poor mental health days in the past 30 days) among employed U.S. adults in the 2018 and 2022 General Social Survey (GSS).

## Study summary

- Data: GSS 2018 and 2022 public-use Stata files (GSS Data Explorer, https://gss.norc.org). The GSS is a nationally representative household survey of U.S. adults.
- Sample: employed respondents (work status 1–3) with valid `wtssnrps` weight: n = 1,446 (2018), n = 2,036 (2022 baseline); 2022 combined sample with `wtssps_as` n = 2,444 (sensitivity).
- Exposures: `wkracism`, `wksexism`, `wkageism` (1 = yes, 2 = no).
- Outcomes: `misswork` > 0 (any sickness absence, past 30 days); `mntlhlth` > 0 (any poor mental health days, past 30 days).
- Models: survey-weighted logistic regression (crude, Model 1, Model 2) with Taylor-linearized standard errors using `vstrat` and `vpsu`; domain analysis for missing covariates.
- Software: Python 3.14.7, NumPy 2.5.3, pandas 3.1.1, SciPy 1.18.1, statsmodels 0.15.0.

## Repository contents

- `code/analysis.py` — main analyses (crude, Model 1, Model 2; 2022 combined-sample sensitivity).
- `code/sensitivity_lite.py` — Model 2-lite (excluding self-rated health) and sex × discrimination interaction models.
- `code/make_figures.py`, `code/make_fig3_and_v02.py` — Figures 1–3 and v0.2 manuscript assembly.
- `results/results_main.md`, `results/results_main.json` — main estimates.
- `results/results_sensitivity.md`, `results/sensitivity_lite.json` — sensitivity estimates.
- `results/feasibility_crude.json` — stage-1 feasibility counts and crude estimates.
- `figures/` — Figure 1 (sample flow), Figure 2 (poor mental health days, Model 2), Figure 3 (sickness absence, Model 2).
- `docs/` — data dictionary, analysis plan, STROBE checklist.
- `manuscript/Manuscript_draft_v0.2.md` — manuscript draft.

## Reproducing the analysis

Download the 2018 and 2022 GSS Stata files from https://gss.norc.org, place `2018.dta` and `2022.dta` in a local directory, update `BASE` in the code scripts, and run `python code/analysis.py` followed by `python code/sensitivity_lite.py`.

## Data availability

The GSS 2018 and 2022 public-use files are available from the GSS Data Explorer (https://gss.norc.org). This repository does not redistribute the microdata.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968.
