"""
Roche Canada Project 2: Oncology Companion Diagnostic Analytics
XmR (biomarker reflex test completion rate) + p-chart (HER2/PD-L1/BRCA concordance rate)
Author: Nicholas Steven | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

np.random.seed(109)

def reflex_xmr(n=24):
    base  = 72.4
    noise = np.random.normal(0, 0.8, n)
    x = base + noise
    x[4]  = 54.2   # COVID pathology lab deferred biopsies + specimen backlog
    x[13] = 86.8   # Roche Foundation Medicine CDx reflex testing protocol launch
    x[21] = 58.4   # respiratory surge lab reallocation to infectious disease testing
    mr     = np.abs(np.diff(x))
    mr_bar = mr.mean()
    x_bar  = x.mean()
    sigma  = mr_bar / 1.128
    ucl    = min(100.0, x_bar + 3 * sigma)
    lcl    = max(0.0,   x_bar - 3 * sigma)
    return x, x_bar, ucl, lcl

def concordance_pchart(n=24):
    p_bar = 0.884
    ni    = 400
    ucl   = min(1.0, p_bar + 3 * np.sqrt(p_bar * (1 - p_bar) / ni))
    lcl   = max(0.0, p_bar - 3 * np.sqrt(p_bar * (1 - p_bar) / ni))
    base  = np.random.normal(p_bar, 0.005, n)
    p     = np.clip(base, p_bar - 0.018, p_bar + 0.018)
    p[5]  = 0.804   # COVID pathologist shortage + remote review quality gaps
    p[14] = 0.948   # Roche VENTANA IQ SYNERGY AI-assisted biomarker scoring calibration
    p[22] = 0.816   # new pathologist credentialing + training cohort variability
    return p, p_bar, ucl, lcl

def plot_charts():
    months = [f"M{i+1}" for i in range(24)]
    x_vals, x_bar, ucl_x, lcl_x = reflex_xmr()
    p_vals, p_bar, ucl_p, lcl_p = concordance_pchart()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor("white")

    ax1.set_facecolor(LGREY)
    ax1.plot(range(24), x_vals, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax1.axhline(x_bar, color=TEAL, linestyle="--", linewidth=1.2, label=f"X-bar={x_bar:.1f}%")
    ax1.axhline(ucl_x, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_x:.1f}%")
    ax1.axhline(lcl_x, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_x:.1f}%")

    ooc = [i for i in range(24) if x_vals[i] > ucl_x or x_vals[i] < lcl_x]
    for i in ooc:
        ax1.plot(i, x_vals[i], "o", color=ORANGE, markersize=9, zorder=4)

    ann = {4: "COVID Pathology Lab\\nDeferred Biopsies", 13: "Foundation Medicine CDx\\nReflex Protocol Launch", 21: "Resp Surge Lab\\nReallocation"}
    for i, lbl in ann.items():
        offset = 10 if x_vals[i] > x_bar else -28
        ax1.annotate(lbl, (i, x_vals[i]), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    cats   = ["HER2\\n36.4%", "PD-L1\\n30.2%", "BRCA\\n22.4%", "MSI/TMB\\n11.0%"]
    c_vals = [36.4, 30.2, 22.4, 11.0]
    c_col  = [BLUE, TEAL, ORANGE, RED]
    for j, (lbl, val, col) in enumerate(zip(cats, c_vals, c_col)):
        ax1.bar(14.8 + j * 2.1, val * 0.16, 1.6, bottom=lcl_x + 0.5,
                color=col, alpha=0.82, zorder=3)
        ax1.text(14.8 + j * 2.1, lcl_x + 0.5 + val * 0.16 + 0.3, lbl.split("\\n")[1],
                 ha="center", fontsize=5.5, fontweight="bold")
        ax1.text(14.8 + j * 2.1, lcl_x - 2.0, lbl.split("\\n")[0], ha="center", fontsize=5.5, color=col)

    ax1.set_xticks(range(24))
    ax1.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax1.set_ylabel("Eligible Oncology Cases with Biomarker Reflex Test Completed (%)", fontsize=8)
    ax1.set_title("Biomarker Reflex Test Completion XmR\\n(X-bar=72.4% | CDx Reflex Protocol +14.4pp | COVID Pathology Backlog -18.2pp | Resp Surge Lab Realloc -14.0pp)", fontsize=9, fontweight="bold", color=BLUE)
    ax1.legend(fontsize=7)
    ax1.grid(axis="y", alpha=0.4)
    ax1.tick_params(axis="y", labelsize=8)

    ax2.set_facecolor(LGREY)
    ax2.plot(range(24), p_vals * 100, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax2.axhline(p_bar * 100, color=TEAL, linestyle="--", linewidth=1.2, label=f"p-bar={p_bar*100:.1f}%")
    ax2.axhline(ucl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_p*100:.1f}%")
    ax2.axhline(lcl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_p*100:.1f}%")

    ooc_p = [i for i in range(24) if p_vals[i] > ucl_p or p_vals[i] < lcl_p]
    for i in ooc_p:
        ax2.plot(i, p_vals[i] * 100, "o", color=ORANGE, markersize=9, zorder=4)

    ann_p = {5: "COVID Pathologist Shortage\\n+Remote Review Gaps", 14: "VENTANA IQ SYNERGY\\nAI Scoring Calibration", 22: "New Pathologist\\nCredentialing Cohort"}
    for i, lbl in ann_p.items():
        offset = 12 if p_vals[i] > p_bar else -28
        ax2.annotate(lbl, (i, p_vals[i] * 100), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    ax2.set_xticks(range(24))
    ax2.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax2.set_ylabel("HER2/PD-L1/BRCA Assay Inter-Lab Concordance Rate (%)", fontsize=8)
    ax2.set_title("Biomarker Concordance Rate p-Chart\\n(p-bar=88.4% | VENTANA AI Scoring +6.4pp | COVID Pathologist Shortage -8.0pp | Credentialing Cohort -6.8pp)", fontsize=9, fontweight="bold", color=BLUE)
    ax2.legend(fontsize=7, loc="lower right")
    ax2.grid(axis="y", alpha=0.4)
    ax2.tick_params(axis="y", labelsize=8)

    fig.text(0.5, 0.01, "Nicholas Steven - github.com/nicholasstevenr",
             ha="center", fontsize=7, color="#888888", style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = "/sessions/focused-epic-turing/mnt/job application/Applications/RocheCanada/chart_p2.png"
    plt.savefig(out, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Saved: {out}")

if __name__ == "__main__":
    plot_charts()
