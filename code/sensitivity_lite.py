# -*- coding: utf-8 -*-
"""敏感性：Model 2-lite（去掉自评健康）与性别交互（探索）。复用阶段2口径。"""
import os, sys, json, math
import numpy as np, pandas as pd
import statsmodels.api as sm
from scipy import stats
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\cluster\paper-radar\_cache"
HERE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-GSS-职场歧视"
Z = 1.959963984540054
VARS = ["wrkstat", "wkracism", "wksexism", "wkageism", "misswork", "mntlhlth",
        "wtssnrps", "vstrat", "vpsu", "age", "sex", "race", "hispanic", "degree",
        "hrs1", "wrkslf", "health", "depress"]

def load(year):
    df = pd.read_stata(os.path.join(BASE, f"{year}.dta"), convert_categoricals=False)
    df.columns = [c.lower() for c in df.columns]
    for v in VARS:
        if v in df.columns:
            df[v] = pd.to_numeric(df[v], errors="coerce")
    return df

def prepare(d):
    d = d.copy()
    d["stratum"] = d["vstrat"]; d["psu"] = d["vpsu"]
    d["employed"] = d["wrkstat"].isin([1, 2, 3]).astype(float)
    for v, out in (("misswork", "missed_work"), ("mntlhlth", "poor_mh")):
        d[out] = d[v].where((d[v] >= 0) & (d[v] <= 30))
        d[out + "_any"] = (d[out] > 0).astype(float).where(d[out].notna())
    for v, out in (("wkracism", "disc_race"), ("wksexism", "disc_sex"), ("wkageism", "disc_age")):
        d[out] = (d[v] == 1).astype(float).where(d[v].isin([1, 2]))
    d["female"] = (d["sex"] == 2).astype(float).where(d["sex"].notna())
    d["age"] = d["age"].where(d["age"].between(18, 89))
    d["degree"] = d["degree"].where(d["degree"].between(0, 4))
    d["race_eth"] = np.select([d["race"] == 1, d["race"] == 2, d["race"] == 3],
                              ["NH_White", "NH_Black", "NH_Other"], default=None)
    d["race_eth"] = np.where(d["hispanic"].fillna(1) > 1, "Hispanic", d["race_eth"])
    d.loc[d["race"].isna(), "race_eth"] = None
    d["race_black"] = (d["race_eth"] == "NH_Black").astype(float)
    d["race_hisp"] = (d["race_eth"] == "Hispanic").astype(float)
    d["race_other"] = (d["race_eth"] == "NH_Other").astype(float)
    d["hrs1"] = d["hrs1"].where((d["hrs1"] > 0) & (d["hrs1"] <= 89))
    d["self_employed"] = (d["wrkslf"] == 1).astype(float).where(d["wrkslf"].notna())
    d["poor_health"] = (d["health"] == 4).astype(float).where(d["health"].notna())
    d["depressed"] = (d["depress"] == 1).astype(float).where(d["depress"].notna())
    return d

def design_var(score, info, strata, psu):
    t = pd.DataFrame(np.asarray(score, float)); t["_h"] = np.asarray(strata); t["_j"] = np.asarray(psu)
    ps = t.groupby(["_h", "_j"], sort=False).sum()
    meat = np.zeros((score.shape[1], score.shape[1]))
    for h, g in ps.groupby(level=0, sort=False):
        Zm = g.to_numpy(float); nh = Zm.shape[0]
        if nh < 2: raise ValueError("lonely PSU")
        Zc = Zm - Zm.mean(axis=0, keepdims=True); meat += (nh / (nh - 1.0)) * (Zc.T @ Zc)
    return np.linalg.pinv(info) @ meat @ np.linalg.pinv(info)

def fit(d, ycol, terms, wcol, dom):
    needed = list(dict.fromkeys([ycol] + terms + [wcol]))
    base = d["stratum"].notna() & d["psu"].notna() & d[wcol].notna() & (d[wcol] > 0) & dom
    sub = d.loc[base & d[needed].notna().all(axis=1)].copy()
    y = sub[ycol].to_numpy(float)
    X = np.column_stack([np.ones(len(sub))] + [sub[t].to_numpy(float) for t in terms])
    w = sub[wcol].to_numpy(float)
    res = sm.GLM(y, X, family=sm.families.Binomial(), var_weights=w).fit(maxiter=200, tol=1e-10)
    beta = np.asarray(res.params, float); mu = np.asarray(res.predict(X), float).ravel()
    info = (X * (w * mu * (1 - mu))[:, None]).T @ X
    sc = X * (w * (y - mu))[:, None]
    scf = np.zeros((len(d), len(terms) + 1)); scf[sub.index.to_numpy(), :] = sc
    des = d.loc[d["stratum"].notna() & d["psu"].notna()]
    V = design_var(scf[des.index.to_numpy(), :], info, des["stratum"].to_numpy(), des["psu"].to_numpy())
    se = np.sqrt(np.diag(V)); lo = np.exp(beta - Z * se); hi = np.exp(beta + Z * se)
    out = {}
    for i, nm in enumerate(["const"] + terms):
        out[nm] = {"OR": float(np.exp(beta[i])), "lo": float(lo[i]), "hi": float(hi[i]), "p": float(2 * stats.norm.sf(abs(beta[i] / se[i])))}
    return {"n": int(len(sub)), "events": int(y.sum()), "terms": out}

M1 = ["age", "female", "race_black", "race_hisp", "race_other", "degree"]
M2L = M1 + ["hrs1", "self_employed", "depressed"]
out = {}
for year in (2018, 2022):
    d = prepare(load(year)); w = d["wtssnrps"]
    base = (d["employed"] == 1) & w.notna() & (w > 0)
    res = {}
    for expo in ["disc_race", "disc_sex", "disc_age"]:
        for ycol in ["poor_mh_any", "missed_work_any"]:
            dom = base & d[expo].notna() & d[ycol].notna()
            r = fit(d, ycol, [expo] + M2L, "wtssnrps", dom)
            res[f"{expo}__{ycol}"] = r
            t = r["terms"][expo]
            print(f"{year} {expo} {ycol}: M2-lite OR {t['OR']:.2f} ({t['lo']:.2f}-{t['hi']:.2f}) n={r['n']}")
    # sex interaction on poor_mh for sexism & ageism
    for expo in ["disc_sex", "disc_age"]:
        d["_inter"] = d[expo] * d["female"]
        terms = [expo, "female", "_inter"] + M1[2:] + ["hrs1", "self_employed", "depressed"]
        r = fit(d, "poor_mh_any", terms, "wtssnrps", base & d[expo].notna() & d["poor_mh_any"].notna())
        res[f"interaction_{expo}"] = r
        t = r["terms"]["_inter"]
        print(f"{year} {expo} x female: OR {t['OR']:.2f} ({t['lo']:.2f}-{t['hi']:.2f}) p={t['p']:.3f}")
    out[str(year)] = res
json.dump(out, open(os.path.join(HERE, "敏感性_lite_交互.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved")
