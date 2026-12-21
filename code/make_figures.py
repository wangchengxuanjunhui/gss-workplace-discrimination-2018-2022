# -*- coding: utf-8 -*-
"""Figures for GSS 2018/2022 workplace discrimination manuscript (v0.1)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-GSS-职场歧视\figures"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})

# ---------------- Figure 1: sample flow ----------------
fig, ax = plt.subplots(figsize=(7.2, 6.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

def box(x, y, w, h, text, fc="#F4F4F4", ec="#333333", fs=8.2):
    b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.35,rounding_size=1.2",
                       linewidth=0.9, edgecolor=ec, facecolor=fc)
    ax.add_patch(b)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, linespacing=1.35)

def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=9,
                                 linewidth=0.9, color="#333333"))

# headings
ax.text(24, 97, "GSS 2018", ha="center", fontsize=11, fontweight="bold")
ax.text(74, 97, "GSS 2022", ha="center", fontsize=11, fontweight="bold")

# 2018 column
box(3, 83, 42, 10, "2018 survey sample\nN = 2,348", fc="#E8F1FA")
box(3, 67, 42, 10, "Employed, valid wtssnrps\nn = 1,446", fc="#E8F1FA")
box(3, 51, 42, 10, "Valid discrimination items\nn = 1,410–1,412", fc="#E8F1FA")
box(3, 35, 42, 10, "Valid outcome items\nn = 1,401–1,409", fc="#E8F1FA")
box(3, 19, 42, 10, "Model 2 complete case\nn = 890–896", fc="#DCEBDD")
for y1, y2 in [(83, 77.5), (67, 61.5), (51, 45.5), (35, 29.5)]:
    arrow(24, y1, 24, y2)

# 2022 column
box(53, 83, 42, 10, "2022 survey sample\nN = 4,149", fc="#E8F1FA")
box(53, 67, 42, 10, "Baseline: employed, valid wtssnrps\nn = 2,036", fc="#E8F1FA")
box(53, 51, 42, 10, "Valid discrimination items\nn = 1,948–1,954", fc="#E8F1FA")
box(53, 35, 42, 10, "Valid outcome items\nn = 1,888–1,917", fc="#E8F1FA")
box(53, 19, 42, 10, "Model 2 complete case\nn = 1,691–1,719", fc="#DCEBDD")
box(53, 4, 42, 10, "Sensitivity: combined wtssps_as\nemployed n = 2,444", fc="#FBEEDC")
for y1, y2 in [(83, 77.5), (67, 61.5), (51, 45.5), (35, 29.5)]:
    arrow(74, y1, 74, y2)
arrow(74, 19, 74, 14.5)

ax.text(50, 0.2, "Counts are unweighted. Ranges span the three discrimination items and two outcomes.",
        ha="center", fontsize=7.5, color="#444444")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "Figure1.png"), dpi=600, bbox_inches="tight")
fig.savefig(os.path.join(OUT, "Figure1.tif"), dpi=600, bbox_inches="tight", pil_kwargs={"compression": "tiff_lzw"})
plt.close(fig)

# ---------------- Figure 2: forest plot (Model 2, poor mental health days) ----------------
rows = [
    ("2018  Race/ethnicity", 0.83, 0.45, 1.55, "#0072B2", "o"),
    ("2018  Gender", 2.29, 1.06, 4.94, "#0072B2", "s"),
    ("2018  Age", 2.07, 1.22, 3.51, "#0072B2", "D"),
    ("2022  Race/ethnicity", 1.02, 0.55, 1.90, "#D55E00", "o"),
    ("2022  Gender", 2.11, 0.99, 4.48, "#D55E00", "s"),
    ("2022  Age", 1.29, 0.62, 2.69, "#D55E00", "D"),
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
ax.set_xscale("log")
ax.set_xlim(0.35, 10)
ax.set_xticks([0.5, 1, 2, 4, 8])
ax.set_xticklabels(["0.5", "1", "2", "4", "8"])
ax.set_yticks(ypos)
ax.set_yticklabels([r[0] for r in rows], fontsize=8.5)
ax.set_ylim(0.4, len(rows) + 0.6)
ax.set_xlabel("Odds ratio (95% CI), log scale", fontsize=9)
ax.tick_params(axis="x", labelsize=8)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
ax.set_title("Poor mental health days: Model 2 odds ratios", fontsize=10, pad=8)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "Figure2.png"), dpi=600, bbox_inches="tight")
fig.savefig(os.path.join(OUT, "Figure2.tif"), dpi=600, bbox_inches="tight", pil_kwargs={"compression": "tiff_lzw"})
plt.close(fig)
print("figures written to", OUT)
