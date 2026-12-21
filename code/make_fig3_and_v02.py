# -*- coding: utf-8 -*-
import os, shutil, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DIR = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-GSS-职场歧视"
FIG = os.path.join(DIR, "figures")

# ---- Figure 3: Model 2 sickness absence forest
rows = [
    ("2018  Race/ethnicity", 1.72, 0.67, 4.40, "#0072B2", "o"),
    ("2018  Gender", 1.63, 0.82, 3.23, "#0072B2", "s"),
    ("2018  Age", 2.57, 1.39, 4.77, "#0072B2", "D"),
    ("2022  Race/ethnicity", 1.38, 0.62, 3.08, "#D55E00", "o"),
    ("2022  Gender", 1.32, 0.74, 2.37, "#D55E00", "s"),
    ("2022  Age", 1.15, 0.65, 2.06, "#D55E00", "D"),
]
fig, ax = plt.subplots(figsize=(6.4, 4.2))
ypos = list(range(len(rows), 0, -1))
ax.axvline(1.0, color="#666666", linestyle="--", linewidth=0.9)
for y, (lab, orv, lo, hi, col, mk) in zip(ypos, rows):
    ax.plot([lo, hi], [y, y], color=col, linewidth=1.4, solid_capstyle="round")
    ax.plot([lo, lo], [y - 0.09, y + 0.09], color=col, linewidth=1.2)
    ax.plot([hi, hi], [y - 0.09, y + 0.09], color=col, linewidth=1.2)
    ax.plot(orv, y, marker=mk, color=col, markersize=6.5)
    ax.text(6.6, y, f"{orv:.2f} ({lo:.2f}–{hi:.2f})", va="center", fontsize=8)
ax.set_xscale("log"); ax.set_xlim(0.35, 10)
ax.set_xticks([0.5, 1, 2, 4, 8]); ax.set_xticklabels(["0.5", "1", "2", "4", "8"])
ax.set_yticks(ypos); ax.set_yticklabels([r[0] for r in rows], fontsize=8.5)
ax.set_ylim(0.4, len(rows) + 0.6)
ax.set_xlabel("Odds ratio (95% CI), log scale", fontsize=9)
ax.tick_params(axis="x", labelsize=8)
for s in ["top", "right"]: ax.spines[s].set_visible(False)
ax.set_title("Any sickness absence: Model 2 odds ratios", fontsize=10, pad=8)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "Figure3.png"), dpi=600, bbox_inches="tight")
fig.savefig(os.path.join(FIG, "Figure3.tif"), dpi=600, bbox_inches="tight", pil_kwargs={"compression": "tiff_lzw"})
plt.close(fig)

# ---- v0.2 manuscript from v0.1
t = open(os.path.join(DIR, "Manuscript_draft_v0.1.md"), encoding="utf-8").read()
t = t.replace("> DRAFT v0.1 — internal candidate draft, 2026-12-21.", "> DRAFT v0.2 — internal candidate draft, 2026-12-21 (adds Figure 3 and events in Table 4; v0.1 preserved).")

# replace Table 4 block
start = t.find("**Table 4.**")
end = t.find("## Figures")
assert start > 0 and end > start
new_t4 = """**Table 4.** Sensitivity analyses: Model 2-lite (excluding self-rated health) and 2022 combined sample (`wtssps_as`). Cell entries are OR (95% CI) [n; events].

| Analysis | Exposure | Poor mental health days | Sickness absence |
|---|---|---|---|
| 2018 Model 2-lite | Race/ethnicity discrimination | 0.82 (0.47–1.43) [1,344; 591] | 1.66 (0.86–3.18) [1,350; 239] |
| 2018 Model 2-lite | Gender discrimination | 2.31 (1.18–4.49) [1,344; 590] | 1.34 (0.74–2.41) [1,350; 237] |
| 2018 Model 2-lite | Age discrimination | 2.43 (1.51–3.92) [1,346; 592] | 2.02 (1.12–3.64) [1,352; 239] |
| 2022 Model 2-lite | Race/ethnicity discrimination | 1.02 (0.55–1.90) [1,692; 800] | 1.37 (0.61–3.09) [1,717; 319] |
| 2022 Model 2-lite | Gender discrimination | 2.06 (0.97–4.40) [1,691; 800] | 1.29 (0.73–2.31) [1,716; 318] |
| 2022 Model 2-lite | Age discrimination | 1.29 (0.61–2.70) [1,693; 799] | 1.14 (0.63–2.05) [1,719; 319] |
| 2022 combined (`wtssps_as`) Model 2 | Race/ethnicity discrimination | 1.12 (0.63–2.00) [2,019; 944] | 1.48 (0.74–2.95) [2,049; 388] |
| 2022 combined (`wtssps_as`) Model 2 | Gender discrimination | 1.90 (0.96–3.74) [2,018; 944] | 1.44 (0.86–2.43) [2,048; 387] |
| 2022 combined (`wtssps_as`) Model 2 | Age discrimination | 1.12 (0.52–2.40) [2,018; 943] | 1.22 (0.69–2.15) [2,049; 388] |

Note. Model 2-lite adjusts for age, sex, race/ethnicity, education, weekly hours, self-employment and past-12-month depression. The 2022 combined sample uses `wtssps_as` (n = 2,444 employed weight-valid). Domain analysis used for variance estimation.

"""
t = t[:start] + new_t4 + t[end:]

# append Figure 3 legend after Figure 2 legend
old_fig2 = t.find("**Figure 2.**")
old_end = t.find("## References")
assert old_fig2 > 0 and old_end > old_fig2
fig3 = """**Figure 3.** Model 2 odds ratios (95% confidence intervals) for the associations of past-12-month workplace discrimination because of race/ethnicity, gender and age with any sickness absence, GSS 2018 and 2022 baseline samples. Model 2 adjusts for age, sex, race/ethnicity, education, weekly hours, self-employment, self-rated health and past-12-month depression. Odds ratios are plotted on a log scale; the dashed line marks OR = 1.0.

"""
t = t[:old_end] + fig3 + t[old_end:]
open(os.path.join(DIR, "Manuscript_draft_v0.2.md"), "w", encoding="utf-8").write(t)
print("v0.2 written; figs:", os.listdir(FIG))
