"""Figures of the Results section. Run with a python that has matplotlib (the fl_bg env has it):

    python paper/fl_cgm/make_figures.py [--png DIR]

Reads (never edits): redo_imperial/results_runs_fl_real1/real1_analysis.json (investigation/real1_analysis.py)
and redo_imperial/results_runs_fl_realft/realft.json (investigation/realft_analysis.py).
Writes: figures/fig_res_client.pdf, fig_res_new.pdf, fig_res_ft.pdf, fig_res_context.pdf. --png also writes PNG
copies to DIR.
Pooled results only: no per-patient number of any cohort is read or drawn.

Every figure is a dot plot of RMSE differences in mg/dL with the 95 % interval of real1_analysis.json.
Colour = the pair (blue: client-site data only, orange: with the public pool). Filled circle = federated,
open square = centralised. Colours are slots 1 and 2 of the palette of the dataviz skill.
In the finetune figure a pale mark is the model before finetuning and the full mark is the model after it.
"""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
RES = HERE.parents[1] / "redo_imperial" / "results_runs_fl_real1"
OUT = HERE / "figures"

HORIZONS = ["30", "60", "120"]
CLIENTS = ["ReplaceBG", "WISDM", "CITY", "T1D-UOM", "ARISES"]
BLUE, ORANGE, INK, SECOND, GRID, AXIS = "#257de0", "#f47230", "#191919", "#666666", "#e7e7e7", "#c2c2c2"
PALE = 0.38     # opacity of the mark of a model before finetuning
STYLE = {   # name: (colour, marker, filled)
    "FedAvg": (BLUE, "o", True), "CL": (BLUE, "s", False),
    "FedDF": (ORANGE, "o", True), "CL + pool": (ORANGE, "s", False),
    "Local": (INK, "D", True),
    "Best single client-site model": (SECOND, "^", True),
    "Mean of the five single client-site models": (SECOND, "^", False),
}
SHARED = ["FedAvg", "CL", "FedDF", "CL + pool"]

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"], "font.size": 7,
    "pdf.fonttype": 42, "axes.edgecolor": AXIS, "axes.linewidth": 0.6, "xtick.color": SECOND,
    "ytick.color": INK, "xtick.labelsize": 6.5, "ytick.labelsize": 7, "axes.labelcolor": SECOND,
})


def offsets(n_groups_sizes):
    """Vertical offsets inside one site row: marks of one group sit close, groups sit apart."""
    out, y = [], 0.0
    for size in n_groups_sizes:
        for i in range(size):
            out.append(y)
            y += 0.13
        y += 0.07
    mid = (out[0] + out[-1]) / 2
    return [o - mid for o in out]


def draw(ax, rows, names, offs, xlim, bold=(), edge=()):
    """rows: list of (label, {name: (v, lo, hi)}); lo and hi may be None (no interval).
    A fourth value is where the model started (before finetuning): a pale mark, joined to the full mark.
    Names in edge are far off the scale: an arrow at the right edge and the value in print."""
    for i, (label, vals) in enumerate(rows):
        for name, off in zip(names, offs):
            if name not in vals:
                continue
            v, lo, hi = vals[name][:3]
            col, mk, filled = STYLE[name]
            y = i + off
            if len(vals[name]) > 3:
                v0 = vals[name][3]
                ax.plot([v0, v], [y, y], color=col, lw=0.6, alpha=PALE, solid_capstyle="butt", zorder=1.5)
                ax.plot([v0], [y], marker=mk, ms=3.6, mew=0.9, mec=col, mfc=col if filled else "white", ls="none",
                        alpha=PALE, zorder=2.5)
            if name in edge:
                w = xlim[1] - xlim[0]
                ax.plot([xlim[1] - 0.03 * w], [y], marker=">", ms=3.4, mew=0.9, mec=col, mfc="white", ls="none",
                        zorder=3)
                ax.text(xlim[1] - 0.065 * w, y, f"{v:+.2f}", ha="right", va="center", fontsize=6, color=SECOND)
                continue
            if lo is not None:
                ax.plot([lo, hi], [y, y], color=col, lw=0.9, solid_capstyle="butt", zorder=2)
            ax.plot([v], [y], marker=mk, ms=3.6, mew=0.9, mec=col, mfc=col if filled else "white", ls="none",
                    zorder=3)
    ax.axvline(0, color="#8a8a8a", lw=0.7, zorder=1)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.set_xlim(*xlim)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows])
    for lab, t in zip([r[0] for r in rows], ax.get_yticklabels()):
        if lab in bold:
            t.set_fontweight("bold")
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", length=2, width=0.5)
    ax.grid(axis="x", color=GRID, lw=0.5, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)


def span(panels, pad=0.06, skip=()):
    """One x range for a row of panels: covers every value and interval, and zero. Names in skip do not count:
    where they fall outside, draw() prints their value at the edge."""
    xs = [0.0]
    for rows in panels:
        for _, vals in rows:
            for name, t in vals.items():
                if name in skip:
                    continue
                v, lo, hi = t[:3]
                xs += [v] + ([lo, hi] if lo is not None else []) + list(t[3:])
    w = max(xs) - min(xs)
    return min(xs) - pad * w, max(xs) + pad * w


def legend(fig, names, ncol, y=0.995, extra=()):
    hs = [Line2D([], [], color=STYLE[n][0], marker=STYLE[n][1], ms=3.6, mew=0.9, lw=0.9, mec=STYLE[n][0],
                 mfc=STYLE[n][0] if STYLE[n][2] else "white") for n in names]
    fig.legend(hs + [e[0] for e in extra], list(names) + [e[1] for e in extra], loc="upper center",
               bbox_to_anchor=(0.5, y), ncol=ncol, frameon=False, fontsize=7, handlelength=1.6, columnspacing=1.6,
               labelcolor=INK)


def grid_fig(blocks, names, offs, xlabel, height, legend_cols, bold=("Mean of the three",), top=0.86, left=0.135,
             skip=(), extra=()):
    """blocks: list of (title, {h: rows}). One row of panels per block, one column per horizon."""
    fig = plt.figure(figsize=(7.1, height))
    gs = fig.add_gridspec(len(blocks), 3, height_ratios=[len(b[1]["30"]) for b in blocks], hspace=0.42, wspace=0.08,
                          left=left, right=0.99, top=top, bottom=0.42 / height)
    for bi, (title, byh) in enumerate(blocks):
        edge = skip if len(byh["30"]) > 1 else ()
        xlim = span([byh[h] for h in HORIZONS], skip=edge)
        if edge:    # a gutter on the right for the printed values
            xlim = (xlim[0], xlim[1] + 0.2 * (xlim[1] - xlim[0]))
        for hi, h in enumerate(HORIZONS):
            ax = fig.add_subplot(gs[bi, hi])
            draw(ax, byh[h], names, offs, xlim, bold, edge)
            if hi:
                ax.set_yticklabels([])
            if bi == 0:
                ax.set_title(f"{h} min", fontsize=8, fontweight="bold", color=INK, pad=13)
            if hi == 0:
                ax.text(0, 1.02, title, transform=ax.transAxes, fontsize=7, fontweight="bold", color=INK,
                        ha="left", va="bottom")
            if bi == len(blocks) - 1 and hi == 1:
                ax.set_xlabel(xlabel, fontsize=7.5, labelpad=4)
    legend(fig, names, legend_cols, extra=extra)
    return fig


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--png", default=None)
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    j = json.loads((RES / "real1_analysis.json").read_text(encoding="utf-8"))
    rmse, diff = j["rmse"], j["diff"]

    def d(group, h, label, site):
        r = {x[0]: x for x in diff[group][h][label]}[site]
        return r[1], r[2], r[3]

    figs = {}

    # --- Figure 1: client sites, each shared model minus the site's own Local
    large, small = {}, {}
    for h in HORIZONS:
        large[h] = [(s, {a: d("client_vs_local", h, f"{a} - Local", s) for a in SHARED})
                    for s in ["ReplaceBG", "WISDM", "CITY"]]
        large[h].append(("Mean of the three", {a: d("client_vs_local_big3", h, f"{a} - Local", "mean")
                                               for a in SHARED}))
        small[h] = [(s, {a: d("client_vs_local", h, f"{a} - Local", s) for a in SHARED})
                    for s in ["T1D-UOM", "ARISES"]]
    figs["fig_res_client"] = grid_fig(
        [("Large client sites", large), ("Small client sites", small)], SHARED, offsets([2, 2]),
        "RMSE minus the RMSE of the site's own local model (mg/dL). Negative: better than the local model.", 3.9, 4)

    # --- Figure 2: new sites, zero-shot, against the new site's own Local
    names2 = ["Best single client-site model", "Mean of the five single client-site models"] + SHARED

    def new_row(h, s):      # j["single"]: the best of the five is chosen again in every bootstrap draw
        st = j["single"][h][s]["stats"]
        vals = {names2[0]: tuple(st["best - Local"][:3]), names2[1]: tuple(st["mean - Local"][:3])}
        if s != "pubmean":
            vals.update({a: d("new_vs_local", h, f"{a} - Local", s) for a in SHARED})
        return vals
    abc, pub = {}, {}
    for h in HORIZONS:
        abc[h] = [("ABC4D", new_row(h, "ABC4D"))]
        rows = [(s, new_row(h, s)) for s in ["Flair", "RT-CGM", "SENCE"]]
        mean = new_row(h, "pubmean")
        mean.update({a: d("new_vs_local_pub", h, f"{a} - Local", "mean") for a in SHARED})
        pub[h] = rows + [("Mean of the three", mean)]
    figs["fig_res_new"] = grid_fig(
        [("Small new site", abc), ("Large new sites", pub)], names2, offsets([2, 2, 2]),
        "RMSE minus the RMSE of the new site's own local model (mg/dL). Negative: better than the local model.", 4.3, 3,
        top=0.83, skip=(names2[1],))

    # --- Figure 3: the large new sites, each shared model before and after finetuning, against the site's own
    # Local model (50 rounds). ABC4D is left out: every finetune there kept the start model.
    rf = json.loads((RES.parent / "results_runs_fl_realft" / "realft.json").read_text(encoding="utf-8"))
    ft = {}
    for h in HORIZONS:
        ft[h] = []
        for s, lab in (("Flair", "Flair"), ("RT-CGM", "RT-CGM"), ("SENCE", "SENCE"), ("mean", "Mean of the three")):
            vals = {}
            for a in SHARED:
                v, lo, hi, _ = rf[f"{h}|{a} ft - Local|{s}"]
                vals[a] = (v, lo, hi, rf[f"{h}|{a} zs - Local|{s}"][0])
            ft[h].append((lab, vals))
    grey = dict(color=SECOND, marker="o", ms=3.6, mew=0.9, mec=SECOND, mfc=SECOND)
    figs["fig_res_ft"] = grid_fig(
        [("Large new sites", ft)], SHARED, offsets([2, 2]),
        "RMSE minus the RMSE of the new site's own local model (mg/dL). Negative: better than the local model.", 3.0, 6,
        top=0.80, extra=[(Line2D([], [], lw=0, alpha=PALE, **grey), "Before finetuning"),
                         (Line2D([], [], lw=0.9, **grey), "After finetuning")])

    # --- Figure 4: 7 days of context minus 6 hours, client sites
    names3 = ["Local"] + SHARED
    ctx = {}
    for h in HORIZONS:
        ctx[h] = [(lab, {a: d(g, h, f"{a} - {a} 6h", "mean") for a in names3})
                  for lab, g in (("All five client sites", "lc_vs_6h"), ("Three large client sites", "lc_vs_6h_big3"))]
    figs["fig_res_context"] = grid_fig(
        [("", ctx)], names3, offsets([1, 2, 2]),
        "RMSE with seven days of context minus RMSE with six hours (mg/dL). Negative: the longer context is better.",
        2.2, 5, bold=(), top=0.76, left=0.19)

    for name, fig in figs.items():
        fig.savefig(OUT / f"{name}.pdf")
        if args.png:
            Path(args.png).mkdir(parents=True, exist_ok=True)
            fig.savefig(Path(args.png) / f"{name}.png", dpi=200)
        plt.close(fig)
    print(f"wrote {len(figs)} figures to {OUT}")


if __name__ == "__main__":
    main()
