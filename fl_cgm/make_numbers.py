"""Write every number the paper uses into generated/*.tex, from the redo's results files (CLAUDE.md: no hand-typed
numbers). Run with any python that has pandas:

    python paper/fl_cgm/make_numbers.py

Reads (never edits):
  redo_imperial/results_runs_fl_real1/real1_analysis.json   (investigation/real1_analysis.py)
  redo_imperial/results_runs_fl_real1/metrics_long.csv, tasks.csv, runs.csv   (fl/export.py)
  redo_imperial/data/cohorts/<cohort>/build_stats.json, rotations.json
  redo_imperial/data/cohorts_h120/DFOUT_pool/pool_summary.json
Writes:
  generated/numbers.tex  macros: \\V{key} value, \\VCI{key} value [CI], \\VK{key} sign count k/5
  generated/tab_*.tex    table bodies
Pooled results only: no per-patient number of any cohort is written.
"""
import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
REDO = HERE.parents[1] / "redo_imperial"
RES = REDO / "results_runs_fl_real1"
OUT = HERE / "generated"

CLIENTS = ["ReplaceBG", "WISDM", "CITY", "T1D-UOM", "ARISES"]
NEW = ["ABC4D", "Flair", "RT-CGM", "SENCE"]
HORIZONS = ["30", "60", "120"]
ARMS = ["Local", "FedAvg", "FedDF", "CL", "CL + pool"]
HOLDER = {"ReplaceBG": "UCL", "WISDM": "UCL", "CITY": "UCL", "T1D-UOM": "Newcastle", "ARISES": "Imperial",
          "ABC4D": "Imperial", "Flair": "public", "RT-CGM": "public", "SENCE": "public"}
NOTE = {"ReplaceBG": "adults, pump", "WISDM": "adults 60 and over", "CITY": "age 14 to 24",
        "T1D-UOM": "UK, adults", "ARISES": "UK, adults", "ABC4D": "UK, adults",
        "Flair": "automated insulin delivery", "RT-CGM": "age 8 to 72", "SENCE": "children 2 to 7"}


def key(s):
    return s.replace(" + pool", "pool").replace(" - ", "vs").replace(" ", "")


def mm(x, sign=False, nd=2):
    s = f"{x:+.{nd}f}" if sign else f"{x:.{nd}f}"
    return s.replace("-", "\\textminus ") if s.startswith("-") else s


def comma(n):
    return f"{n:,}".replace(",", "{,}")


class Macros:
    def __init__(self):
        self.lines = []

    def put(self, k, v):
        self.lines.append(f"\\expandafter\\def\\csname n@{k}\\endcsname{{{v}}}")

    def diff(self, k, row):
        _, v, lo, hi, kk = row
        self.put(k, mm(v, True))
        self.put(k + "/ci", f"{mm(v, True)} [{mm(lo, True)}, {mm(hi, True)}]")
        self.put(k + "/k", f"{kk}/5")
        self.put(k + "/abs", mm(abs(v)))


def main():
    OUT.mkdir(exist_ok=True)
    j = json.loads((RES / "real1_analysis.json").read_text(encoding="utf-8"))
    M = Macros()

    # --- RMSE by set: rmse/<h>/<model>/<set>
    for k, v in list(j["rmse"].items()):
        h, model, s = k.split("|")
        M.put(f"rmse/{h}/{key(model)}/{s}", mm(v))
    models = sorted({k.split("|")[1] for k in j["rmse"]})
    for h in HORIZONS:          # plain mean over the sets, as in summary_real1.md
        for m in models:
            for name, sets in (("client mean", CLIENTS), ("new mean", NEW)):
                vals = [j["rmse"].get(f"{h}|{m}|{s}") for s in sets]
                if all(v is not None for v in vals):
                    j["rmse"][f"{h}|{m}|{name}"] = sum(vals) / len(vals)
                    M.put(f"rmse/{h}/{key(m)}/{name.replace(' ', '')}", mm(sum(vals) / len(vals)))

    # --- paired differences: d/<group>/<h>/<label>/<site>
    for g, byh in j["diff"].items():
        for h, bylab in byh.items():
            for lab, rows in bylab.items():
                for row in rows:
                    M.diff(f"d/{g}/{h}/{key(lab)}/{row[0]}", row)

    # --- data: patients, real patient-days, test patients per rotation
    data_rows = []
    tot = {"client": [0, 0.0], "new": [0, 0.0]}
    for c in CLIENTS + NEW:
        b = json.loads((REDO / "data" / "cohorts" / c / "build_stats.json").read_text(encoding="utf-8"))
        days = sum(b[s]["real_patient_days"] for s in ("train", "val", "test"))
        n = j["sets"][c]["patients"]
        ppr = j["sets"][c]["patients_per_rotation"]
        role = "client" if c in CLIENTS else "new"
        tot[role][0] += n
        tot[role][1] += days
        M.put(f"data/{c}/patients", comma(n))
        M.put(f"data/{c}/days", comma(round(days)))
        tp = f"{min(ppr)}" if min(ppr) == max(ppr) else f"{min(ppr)} to {max(ppr)}"
        data_rows.append(f"{c} & {'Client' if role == 'client' else 'New site'} & {HOLDER[c]} & {NOTE[c]} & "
                         f"{comma(n)} & {comma(round(days))} & {tp} \\\\")
    for r, (n, d) in tot.items():
        M.put(f"data/{r}/patients", comma(n))
        M.put(f"data/{r}/days", comma(round(d)))
    (OUT / "tab_data.tex").write_text("\n".join(data_rows) + "\n", encoding="utf-8")

    pool = json.loads((REDO / "data" / "cohorts_h120" / "DFOUT_pool" / "pool_summary.json").read_text(encoding="utf-8"))
    M.put("pool/days", comma(round(pool["total"])))
    M.put("pool/patients", comma(sum(pool["sources"].values())))
    M.put("pool/nsources", str(len(pool["sources"])))

    # --- model size, run and task counts
    met = pd.read_csv(RES / "metrics_long.csv")
    M.put("model/params", comma(int(met.loc[met.arm == "fedavg_lc", "params"].iloc[0])))
    M.put("model/params6h", comma(int(met.loc[met.arm == "fedavg_6h", "params"].iloc[0])))
    tasks = pd.read_csv(RES / "tasks.csv")
    M.put("run/tasks", comma(len(tasks)))
    M.put("run/taskhours", comma(round(tasks.seconds.sum() / 3600)))
    runs = pd.read_csv(RES / "runs.csv")
    M.put("run/runs", comma(len(runs)))

    # --- convergence
    conv = j["conv"]
    shared = ["FedAvg LC", "FedDF LC", "CL LC", "CL + pool LC", "FedAvg 6h", "FedDF 6h", "CL 6h", "CL + pool 6h"]
    best = [r["best"] for a in shared for r in conv[a]]
    M.put("conv/shared/n", str(len(best)))
    M.put("conv/shared/at50", str(sum(b == 50 for b in best)))
    M.put("conv/shared/bestmin", str(min(best)))
    for a in shared:
        hs = [r["hours"] for r in conv[a]]
        M.put(f"conv/{key(a)}/hours", f"{min(hs):.1f} to {max(hs):.1f}")
    for a in ["Local LC ReplaceBG", "Local LC WISDM", "Local LC CITY", "Local LC ARISES", "Local LC T1D-UOM",
              "Local LC ABC4D"]:
        bs = [r["best"] for r in conv[a]]
        M.put(f"conv/{key(a)}/best", " / ".join(map(str, bs)))
        M.put(f"conv/{key(a)}/at50", str(sum(b == 50 for b in bs)))
        M.put(f"conv/{key(a)}/max", str(max(bs)))
    ft = j["ft"]
    M.put("ft/abc4d/n", str(len(ft)))
    M.put("ft/abc4d/kept", str(sum(r["best_epoch"] == 0 for r in ft)))

    # --- tables
    def rmse_table(h):
        rows = []
        for s in CLIENTS + ["client mean"] + NEW + ["new mean"]:
            cells = [j["rmse"].get(f"{h}|{m}|{s}") for m in ["Persistence"] + ARMS]
            name = s if "mean" not in s else f"\\textit{{Mean, {s.split()[0]} sites}}"
            vals = [mm(v) if v is not None else "" for v in cells]
            ok = [v for v in cells[1:] if v is not None]
            vals = [f"\\textbf{{{x}}}" if (cells[i] is not None and i > 0 and cells[i] == min(ok)) else x
                    for i, x in enumerate(vals)]
            rows.append(f"{name} & " + " & ".join(vals) + " \\\\")
            if s in ("client mean",):
                rows.append("\\midrule")
        return "\n".join(rows) + "\n"
    for h in HORIZONS:
        (OUT / f"tab_rmse_{h}.tex").write_text(rmse_table(h), encoding="utf-8")

    def diff_table(group, sites, labels):
        rows = []
        for h in HORIZONS:
            rows.append(f"\\multicolumn{{{len(sites) + 1}}}{{l}}{{\\textit{{{h} min}}}} \\\\")
            for lab in labels:
                d = {r[0]: r for r in j["diff"][group][h][lab]}
                cells = []
                for s in sites:
                    _, v, lo, hi, kk = d[s]
                    cells.append(f"{mm(v, True)} {{\\scriptsize[{mm(lo, True)}, {mm(hi, True)}]}}")
                rows.append(f"{lab.replace(' - Local', '')} & " + " & ".join(cells) + " \\\\")
        return "\n".join(rows) + "\n"
    labs = ["FedAvg - Local", "FedDF - Local", "CL - Local", "CL + pool - Local"]
    (OUT / "tab_diff_client.tex").write_text(diff_table("client_vs_local", CLIENTS + ["mean"], labs),
                                             encoding="utf-8")
    (OUT / "tab_diff_new.tex").write_text(diff_table("new_vs_local", NEW + ["mean"], labs), encoding="utf-8")
    cl_labs = ["FedAvg - CL", "FedDF - CL", "FedDF - CL + pool", "CL + pool - CL", "FedDF - FedAvg"]
    rows = []
    for lab in cl_labs:
        cells = []
        for g in ("client_vs_cl", "new_vs_cl"):
            for h in HORIZONS:
                r = {x[0]: x for x in j["diff"][g][h][lab]}["mean"]
                cells.append(f"{mm(r[1], True)} {{\\scriptsize[{mm(r[2], True)}, {mm(r[3], True)}]}}")
        rows.append(f"{lab} & " + " & ".join(cells) + " \\\\")
    (OUT / "tab_fl_cl.tex").write_text("\n".join(rows) + "\n", encoding="utf-8")
    rows = []
    for lab in ["Local - Local 6h", "FedAvg - FedAvg 6h", "FedDF - FedDF 6h", "CL - CL 6h",
                "CL + pool - CL + pool 6h"]:
        cells = []
        for h in HORIZONS:
            r = {x[0]: x for x in j["diff"]["lc_vs_6h"][h][lab]}["mean"]
            cells.append(f"{mm(r[1], True)} {{\\scriptsize[{mm(r[2], True)}, {mm(r[3], True)}]}}")
        rows.append(f"{lab.split(' - ')[0]} & " + " & ".join(cells) + " \\\\")
    (OUT / "tab_context.tex").write_text("\n".join(rows) + "\n", encoding="utf-8")

    # --- Results session (2026-12-09), block 1: the master table, generated/tab_master.tex.
    # Rows = what the model trained on, columns = test site, cell = RMSE at 30 / 60 / 120 min.
    # \best = lowest in the column at that horizon (Persistence left out). \owncell = a Local model on its own site.
    def trained(row, s, h):
        if row.startswith("Local "):
            return j["rmse"].get(f"{h}|Local|{s}") if row[6:] == s else j["rmse"].get(f"{h}|{row}|{s}")
        return j["rmse"].get(f"{h}|{row}|{s}")
    groups = [("Trained on client-site data", [f"Local {c}" for c in CLIENTS] + ["FedAvg", "CL"]),
              ("Trained on client-site data and the public pool", ["FedDF", "CL + pool"]),
              ("Trained on new-site data", [f"Local {c}" for c in NEW]),
              ("No training", ["Persistence"])]
    sites = CLIENTS + NEW
    scored = [r for _, rs in groups for r in rs if r != "Persistence"]
    low = {(s, h): min(v for v in (trained(r, s, h) for r in scored) if v is not None)
           for s in sites for h in HORIZONS}
    rows = []
    for gi, (gname, grows) in enumerate(groups):
        if gi:
            rows.append("\\addlinespace")
        rows.append(f"\\multicolumn{{{len(sites) + 1}}}{{l}}{{\\textit{{{gname}}}}} \\\\")
        for r in grows:
            cells = []
            for s in sites:
                vals = [trained(r, s, h) for h in HORIZONS]
                if vals[0] is None:
                    cells.append("--")
                    continue
                txt = "\\,/\\,".join(f"\\best{{{mm(v)}}}" if (r != "Persistence" and v == low[(s, h)]) else mm(v)
                                     for v, h in zip(vals, HORIZONS))
                cells.append(f"\\owncell{{{txt}}}" if r == f"Local {s}" else txt)
            name = {"FedAvg": "FedAvg, five sites", "CL": "CL, five sites", "FedDF": "FedDF, five sites",
                    "CL + pool": "CL + pool, five sites"}.get(r, r.replace("Local ", "Local, "))
            rows.append(f"{name} & " + " & ".join(cells) + " \\\\")
    (OUT / "tab_master.tex").write_text("\n".join(rows) + "\n", encoding="utf-8")

    # --- Results session, block 2: single client-site models at the new sites, against the new site's own Local.
    # Point values only (differences of pooled RMSE). real1_analysis.json has no interval for them yet.
    shared_arms = ["FedAvg", "CL", "FedDF", "CL + pool"]
    wins = {a: 0 for a in shared_arms}
    for h in HORIZONS:
        acc = {"best": [], "mean": []}
        for s in NEW:
            own = j["rmse"][f"{h}|Local|{s}"]
            single = {c: j["rmse"][f"{h}|Local {c}|{s}"] for c in CLIENTS}
            bc = min(single, key=single.get)
            mean5 = sum(single.values()) / len(single)
            M.put(f"single/{h}/bestname/{s}", bc)
            M.put(f"single/{h}/bestvsLocal/{s}", mm(single[bc] - own, True))
            M.put(f"single/{h}/meanvsLocal/{s}", mm(mean5 - own, True))
            if s != "ABC4D":
                acc["best"].append(single[bc] - own)
                acc["mean"].append(mean5 - own)
            for a in shared_arms:
                d = j["rmse"][f"{h}|{a}|{s}"] - single[bc]
                M.put(f"single/{h}/{key(a)}vsbest/{s}", mm(d, True))
                wins[a] += d < 0
        for k2, v in acc.items():       # plain mean over Flair, RT-CGM, SENCE
            M.put(f"single/{h}/{k2}vsLocal/pubmean", mm(sum(v) / len(v), True))
    M.put("single/ncells", str(len(HORIZONS) * len(NEW)))
    for a in shared_arms:
        M.put(f"single/{key(a)}/winsbest", str(wins[a]))

    (OUT / "numbers.tex").write_text(
        "% generated by make_numbers.py: do not edit\n" + "\n".join(M.lines) + "\n", encoding="utf-8")
    print(f"wrote {len(M.lines)} macros and {len(list(OUT.glob('tab_*.tex')))} tables to {OUT}")


if __name__ == "__main__":
    main()
