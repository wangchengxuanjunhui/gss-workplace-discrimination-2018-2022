# -*- coding: utf-8 -*-
"""阶段2 探索性分析：GSS 2018/2022 职场歧视（wkracism 种族 / wksexism 性别 / wkageism 年龄）
与过去30天因病缺勤(misswork)、心理健康不适天数(mntlhlth)。
主权重 wtssnrps，2022 baseline 样本；设计变量 vstrat/vpsu，Taylor 线性化。
仅探索性横断面关联，不作因果结论。"""
import os, json, math
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\cluster\paper-radar\_cache"
HERE = os.path.dirname(os.path.abspath(__file__))
Z = 1.959963984540054
VARS = ["wrkstat", "wkracism", "wksexism", "wkageism", "misswork", "mntlhlth",
        "wtssnrps", "wtssps", "wtssps_as", "vstrat", "vpsu",
        "age", "sex", "race", "hispanic", "degree", "hrs1", "wrkslf",
        "health", "depress"]


def load(year):
    df = pd.read_stata(os.path.join(BASE, f"{year}.dta"), convert_categoricals=False)
    df.columns = [c.lower() for c in df.columns]
    for v in VARS:
        if v in df.columns:
            df[v] = pd.to_numeric(df[v], errors="coerce")
    return df


def prepare(d):
    d = d.copy()
    d["stratum"] = d["vstrat"]
    d["psu"] = d["vpsu"]
    d["employed"] = d["wrkstat"].isin([1, 2, 3]).astype(float)
    d["female"] = (d["sex"] == 2).astype(float).where(d["sex"].notna())
    d["age"] = d["age"].where(d["age"].between(18, 89))
    d["degree"] = d["degree"].where(d["degree"].between(0, 4))
    d["race_eth"] = np.select(
        [d["race"] == 1, d["race"] == 2, d["race"] == 3],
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
    for v, out in (("wkracism", "disc_race"), ("wksexism", "disc_sex"), ("wkageism", "disc_age")):
        d[out] = (d[v] == 1).astype(float).where(d[v].isin([1, 2]))
    for v, out in (("misswork", "missed_work"), ("mntlhlth", "poor_mh")):
        d[out] = d[v].where((d[v] >= 0) & (d[v] <= 30))
        d[out + "_any"] = (d[out] > 0).astype(float).where(d[out].notna())
    return d


def design_var(score, info, strata, psu):
    t = pd.DataFrame(np.asarray(score, dtype=float))
    t["_h"] = np.asarray(strata)
    t["_j"] = np.asarray(psu)
    psu_scores = t.groupby(["_h", "_j"], sort=False).sum()
    p = score.shape[1]
    meat = np.zeros((p, p))
    n_h = []
    for h, g in psu_scores.groupby(level=0, sort=False):
        Zmat = g.to_numpy(dtype=float)
        nh = Zmat.shape[0]
        n_h.append(nh)
        if nh < 2:
            raise ValueError(f"lonely PSU in stratum {h}")
        Zc = Zmat - Zmat.mean(axis=0, keepdims=True)
        meat += (nh / (nh - 1.0)) * (Zc.T @ Zc)
    try:
        Iinv = np.linalg.inv(info)
    except np.linalg.LinAlgError:
        Iinv = np.linalg.pinv(info)
    V = Iinv @ meat @ Iinv
    return V, {"n_strata": len(n_h), "n_psu": int(sum(n_h)),
               "psu_min": int(min(n_h)), "psu_max": int(max(n_h))}


def fit_logit(df_full, ycol, terms, weight_col, label, domain_mask=None):
    # 域分析：方差计算保留全部抽样行（非域行 score=0），避免删失协变量后出现 lonely PSU
    needed = list(dict.fromkeys([ycol] + list(terms) + [weight_col]))
    base_mask = df_full["stratum"].notna() & df_full["psu"].notna() & df_full[weight_col].notna() & (df_full[weight_col] > 0)
    if domain_mask is not None:
        base_mask = base_mask & domain_mask
    sub = df_full.loc[base_mask & df_full[needed].notna().all(axis=1)].copy()
    y = sub[ycol].to_numpy(dtype=float)
    X = np.column_stack([np.ones(len(sub))] + [sub[t].to_numpy(dtype=float) for t in terms])
    names = ["const"] + list(terms)
    w = sub[weight_col].to_numpy(dtype=float)
    res = sm.GLM(y, X, family=sm.families.Binomial(), var_weights=w).fit(maxiter=200, tol=1e-10)
    beta = np.asarray(res.params, dtype=float)
    mu = np.asarray(res.predict(X), dtype=float).ravel()
    info = (X * (w * mu * (1.0 - mu))[:, None]).T @ X
    score_sub = X * (w * (y - mu))[:, None]
    score_full = np.zeros((len(df_full), score_sub.shape[1]))
    score_full[sub.index.to_numpy(), :] = score_sub
    des = df_full.loc[df_full["stratum"].notna() & df_full["psu"].notna()]
    V, dinfo = design_var(score_full[des.index.to_numpy(), :], info,
                          des["stratum"].to_numpy(), des["psu"].to_numpy())
    se = np.sqrt(np.diag(V))
    z = beta / se
    p = 2.0 * stats.norm.sf(np.abs(z))
    coef = {}
    for i, nm in enumerate(names):
        coef[nm] = {"beta": float(beta[i]), "se": float(se[i]),
                    "OR": float(np.exp(beta[i])),
                    "ci_low": float(np.exp(beta[i] - Z * se[i])),
                    "ci_high": float(np.exp(beta[i] + Z * se[i])),
                    "z": float(z[i]), "p": float(p[i])}
    keeps = [t for t in terms if t in ("disc_race", "disc_sex", "disc_age")]
    return {"label": label, "n": int(len(sub)), "events": int(y.sum()),
            "weight_col": weight_col, "converged": bool(getattr(res, "converged", True)),
            "design": dinfo, "coef": coef,
            "exposure_terms": {k: coef[k] for k in keeps}}


def svy_ratio(num, den, w, strata, psu):
    num, den, w = map(lambda a: np.asarray(a, dtype=float), (num, den, w))
    strata = np.asarray(strata); psu = np.asarray(psu)
    mask = np.isfinite(num) & np.isfinite(den) & np.isfinite(w) & (w > 0)
    num, den, w, strata, psu = num[mask], den[mask], w[mask], strata[mask], psu[mask]
    sw = float((w * den).sum())
    if sw <= 0:
        return {"n": 0}
    R = float((w * num).sum() / sw)
    z = w * (num - R * den) / sw
    t = pd.DataFrame({"h": strata, "j": psu, "z": z})
    ps = t.groupby(["h", "j"], sort=False)["z"].sum().reset_index()
    V = 0.0
    for h, g in ps.groupby("h", sort=False):
        nh = len(g)
        if nh < 2:
            raise ValueError(f"lonely PSU in stratum {h}")
        zz = g["z"].to_numpy()
        V += (nh / (nh - 1.0)) * float(((zz - zz.mean()) ** 2).sum())
    se = math.sqrt(max(V, 0.0))
    return {"n": int((den > 0).sum()), "estimate": R, "se": se,
            "ci_low": R - Z * se, "ci_high": R + Z * se}


def prevalence(d, yany, expo, weight_col, base_mask):
    out = {}
    for g, lab in ((0.0, "unexposed"), (1.0, "exposed")):
        dom = base_mask & d[expo].notna() & d[yany].notna() & (d[expo] == g) & (d[weight_col] > 0)
        num = np.where(dom, d[yany].fillna(0).to_numpy(), 0.0)
        den = dom.astype(float).to_numpy()
        st = svy_ratio(num, den, d[weight_col].to_numpy(), d["stratum"].to_numpy(), d["psu"].to_numpy())
        out[lab] = {"n": int(dom.sum()), "weighted_pct": round(100 * st["estimate"], 2),
                    "se_pct": round(100 * st["se"], 2),
                    "ci_low_pct": round(100 * st["ci_low"], 2),
                    "ci_high_pct": round(100 * st["ci_high"], 2)}
    return out


M1 = ["age", "female", "race_black", "race_hisp", "race_other", "degree"]
M2 = M1 + ["hrs1", "self_employed", "poor_health", "depressed"]


def run_block(d, weight_col, label, base_mask):
    out = {"label": label, "weight_col": weight_col,
           "base_n": int(base_mask.sum()),
           "n_employed_weight_valid": int(base_mask.sum()),
           "base_weight_sum": float(d.loc[base_mask, weight_col].sum())}
    pairs = [("disc_race", "missed_work_any", "种族歧视→因病缺勤"),
             ("disc_race", "poor_mh_any", "种族歧视→心理健康不适"),
             ("disc_sex", "missed_work_any", "性别歧视→因病缺勤"),
             ("disc_sex", "poor_mh_any", "性别歧视→心理健康不适"),
             ("disc_age", "missed_work_any", "年龄歧视→因病缺勤"),
             ("disc_age", "poor_mh_any", "年龄歧视→心理健康不适")]
    cov_ok = d[M1 + ["out"]].notna().all(axis=1) if False else None
    for expo, ycol, desc in pairs:
        sub = d.loc[base_mask & d[expo].notna() & d[ycol].notna()].copy()
        cell = {"desc": desc, "n_pair": int(len(sub)), "events": int(sub[ycol].sum()),
                "prevalence": prevalence(d, ycol, expo, weight_col, base_mask)}
        dom = base_mask & d[expo].notna() & d[ycol].notna()
        cell["crude"] = fit_logit(d, ycol, [expo], weight_col, desc + " crude", dom)
        dom1 = dom & d[M1].notna().all(axis=1)
        cell["model1"] = fit_logit(d, ycol, [expo] + M1, weight_col, desc + " model1", dom1)
        dom2 = dom & d[M2].notna().all(axis=1)
        cell["model2"] = fit_logit(d, ycol, [expo] + M2, weight_col, desc + " model2", dom2)
        out[f"{expo}__{ycol}"] = cell
    return out


results = {}
for year in (2018, 2022):
    d = prepare(load(year))
    w = d["wtssnrps"]
    base = (d["employed"] == 1) & w.notna() & (w > 0)
    if year == 2022:
        # wtssnrps 仅覆盖 baseline 3,544 人；缺失即排除 oversample
        res = {"n_total": int(len(d)), "n_employed_weight_valid": int(base.sum()),
               "main": run_block(d, "wtssnrps", f"{year} baseline wtssnrps", base)}
        w2 = d["wtssps_as"]
        base2 = (d["employed"] == 1) & w2.notna() & (w2 > 0)
        res["sensitivity_combined_wtssps_as"] = run_block(
            d, "wtssps_as", f"{year} combined wtssps_as", base2)
        results[str(year)] = res
    else:
        results[str(year)] = {"n_total": int(len(d)), "n_employed_weight_valid": int(base.sum()),
                              "main": run_block(d, "wtssnrps", f"{year} wtssnrps", base)}

with open(os.path.join(HERE, "结果.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)


def fmt(term):
    return f"OR {term['OR']:.2f}（95%CI {term['ci_low']:.2f}–{term['ci_high']:.2f}，p={term['p']:.4g}）"


lines = ["# 阶段2 探索性分析结果：GSS 2018/2022 职场歧视与缺勤/心理健康", "",
         "> 2026-12-21 ｜ 探索性横断面关联；主权重 wtssnrps，设计 vstrat/vpsu 线性化 SE；2022 合并样本 wtssps_as 敏感性。不作因果结论。", ""]
for year in ("2018", "2022"):
    r = results[year]
    lines += [f"## {year} baseline（wtssnrps，在职有效 n={r['n_employed_weight_valid']}）", ""]
    for key, cell in r["main"].items():
        if not isinstance(cell, dict):
            continue
        expo, ycol = key.split("__")
        lines += [f"### {cell['desc']}（n={cell['n_pair']}，事件={cell['events']}）", ""]
        pv = cell["prevalence"]
        lines += [f"- 加权患病率：暴露组 {pv['exposed']['weighted_pct']}%（n={pv['exposed']['n']}） vs 未暴露组 {pv['unexposed']['weighted_pct']}%（n={pv['unexposed']['n']}）"]
        for mod in ("crude", "model1", "model2"):
            m = cell[mod]
            lines.append(f"- {mod}（n={m['n']}，事件={m['events']}）：{fmt(m['exposure_terms'][expo])}")
        lines.append("")
    if year == "2022":
        s = r["sensitivity_combined_wtssps_as"]
        lines += [f"## 2022 合并样本敏感性（wtssps_as，在职有效 n={s['n_employed_weight_valid']}）", ""]
        for key, cell in s.items():
            if not isinstance(cell, dict):
                continue
            expo = key.split("__")[0]
            lines.append(f"- {cell['desc']}：crude {fmt(cell['crude']['exposure_terms'][expo])}；model2 {fmt(cell['model2']['exposure_terms'][expo])}（n={cell['model2']['n']}）")
        lines.append("")

with open(os.path.join(HERE, "结果.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("\n".join(lines[:60]))
