"""Write every number the paper uses into generated/*.tex, from the redo's results files (CLAUDE.md: no hand-typed
numbers). Run with any python that has pandas:

    python paper/fl_cgm/make_numbers.py

Reads (never edits):
  redo_imperial/results_runs_fl_real1/real1_analysis.json   (investigation/real1_analysis.py)
  redo_imperial/results_runs_fl_real1/metrics_long.csv, tasks.csv, runs.csv   (fl/export.py)
  redo_imperial/results_runs_fl_realft/realft.json   (investigation/realft_analysis.py)
  redo_imperial/results_runs_fl_real_local100/local100.json   (investigation/local100_analysis.py)
  redo_imperial/data/cohorts/<cohort>/build_stats.json, rotations.json
  redo_imperial/data/cohorts_h120/DFOUT_pool/pool_summary.json
  redo_imperial/campaigns/{real1,realft,expLC,real_local,expArch,expArch2,real_local6h}/campaign.json (settings only)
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
HOLDER = {"ReplaceBG": "UCL", "WISDM": "Newcastle", "CITY": "UCL", "T1D-UOM": "UCL", "ARISES": "Imperial",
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


# --- Methods session (2026-12-09): the settings of the run and the dataset table of the Methods.
# Settings are read from the campaign files that built the runs, and each is asserted to be the same in every run
# it is quoted for, so the Methods text cannot drift from what ran. Keys: met/... ; table: generated/tab_met_data.tex.
MET_ACCESS = {"ARISES": "proprietary", "ABC4D": "proprietary", "OhioT1DM": "data use agreement"}   # others: public
MET_CITE = {"ReplaceBG": "aleppo2017replacebg", "WISDM": "pratley2020wisdm", "CITY": "laffel2020city",
            "T1D-UOM": "alsuhaymi2025t1duom", "ARISES": "zhu2022arises", "ABC4D": "abc4d_nct",
            "Flair": "bergenstal2021flair", "RT-CGM": "jdrf2008rtcgm,jdrf2009rtcgm", "SENCE": "sence2021cgm",
            "CLVer": "mcvean2023clver", "SHD": "weinstock2016shd", "CTR3": "jaeb_ctr3",
            "BrisT1D": "james2025brist1dpaper", "HUPA-UCM": "hidalgo2024hupaucm", "OhioT1DM": "marling2020ohio",
            "ShanghaiT1DM": "zhao2023shanghai", "D1NAMO": "dubosson2018d1namo"}
MET_POOL_NOTE = {"CLVer": "age 7 to 17, new diagnosis, standard care", "SHD": "adults 60 and over",
                 "CTR3": "adults, automated insulin delivery", "BrisT1D": "UK, young adults",
                 "HUPA-UCM": "FreeStyle Libre 2 users", "OhioT1DM": "--", "ShanghaiT1DM": "China", "D1NAMO": "--"}


def methods_block(M, j):
    import math
    import re

    def runs_of(name):
        c = json.loads((REDO / "campaigns" / name / "campaign.json").read_text(encoding="utf-8"))
        return c, (list(c["runs"].values()) if isinstance(c["runs"], dict) else list(c["runs"]))

    def one(vals, what):
        s = {json.dumps(v, sort_keys=True) for v in vals}
        assert len(s) == 1, (what, sorted(s))
        return json.loads(next(iter(s)))

    def rng(vals):
        lo, hi = min(vals), max(vals)
        return comma(lo) if lo == hi else f"{comma(lo)} to {comma(hi)}"

    camp, runs = runs_of("real1")
    _, ft_runs = runs_of("realft")
    train = [r for r in runs if r["kind"] in ("fl", "central")]
    fts = [r for r in runs + ft_runs if r["kind"] == "finetune"]
    ta = lambda r: r["cfg"]["train_args"]
    da = lambda r: r["cfg"]["data_args"]
    ma = lambda r: r["cfg"]["model_args"]

    # optimiser, loss, rounds
    lr = one([ta(r)["proposer_learning_rate"] for r in train] + [r["lr"] for r in fts], "lr")
    e = round(math.log10(lr))
    assert abs(10 ** e - lr) < 1e-12, lr
    M.put("met/lr", f"10^{{{e}}}")
    assert one([ta(r)["proposer_train_optimizer_name"] for r in train + fts], "optimiser") == "adam"
    assert one([ta(r)["proposer_train_weight_decay"] for r in train + fts], "weight decay") == 0
    assert one([ta(r)["proposer_grad_clip"] for r in train + fts], "clip") == 0
    assert one([ta(r)["proposer_loss_type"] for r in train + fts], "loss") == "mse"
    assert one([ta(r)["proposer_train_lr_scheduler_type"] for r in train + fts], "schedule") == "constant"
    assert one([bool(ta(r).get("persist_client_opt")) for r in train], "kept Adam") is True
    M.put("met/batch", str(one([ta(r)["proposer_train_batch_size"] for r in train + fts], "batch")))
    M.put("met/rounds", str(one([r["rounds"] for r in train], "rounds")))
    M.put("met/patience", str(one([r["patience"] for r in train], "patience")))
    M.put("met/seeds", f"{min(camp['seeds'])} to {max(camp['seeds'])}")
    M.put("met/rotations", str(len(camp["rotations"])))

    # windows and inputs
    step = one([da(r)["sampling_minutes"] for r in train + fts], "grid")
    seq = one([da(r)["seq_len"] for r in train + fts], "seq_len")
    pred = one([da(r)["pred_len"] for r in train + fts], "pred_len")
    assert one([da(r)["causal_inputs"] for r in train + fts], "causal") is True
    assert one([da(r)["stride"] for r in train + fts], "stride") == 1
    assert one([bool(da(r).get("use_bolus")) for r in train + fts], "CGM only") is False
    M.put("met/grid/min", str(step))
    M.put("met/ctx/steps", str(seq))
    M.put("met/ctx/hours", f"{seq * step / 60:g}")
    M.put("met/pred/steps", str(pred))
    M.put("met/pred/min", str(pred * step))
    M.put("met/win/hours", f"{(seq + pred) * step / 60:g}")
    M.put("met/label", str(one([da(r)["label_len"] for r in train + fts], "label_len")))
    M.put("met/gap/min", str(one([da(r)["max_gap_steps"] for r in train + fts], "gap") * step))
    M.put("met/valstride", str(one([da(r)["val_stride"] for r in train + fts], "val stride")))
    lc = [r for r in train + fts if da(r).get("history")]
    assert len(lc) < len(train + fts)                       # the six-hour runs have no history
    (b1, k1), (b2, k2) = one([da(r)["history"] for r in lc], "history layout")
    M.put("met/hist/tokens", str(b1 + b2))
    M.put("met/hist/min1", str(k1 * step))
    M.put("met/hist/hours1", f"{b1 * k1 * step / 60:g}")
    M.put("met/hist/min2", str(k2 * step))
    M.put("met/hist/days2", f"{b2 * k2 * step / 1440:g}")
    M.put("met/hist/days", f"{(b1 * k1 + b2 * k2 + seq) * step / 1440:g}")

    # model
    for k_, name in (("d_model", "dmodel"), ("n_heads", "heads"), ("e_layers", "elayers"), ("d_layers", "dlayers"),
                     ("d_ff", "dff"), ("dropout", "dropout")):
        M.put(f"met/model/{name}", f"{one([ma(r)[k_] for r in train + fts], k_):g}")
    assert one([ma(r).get("target") for r in train + fts], "target") == "delta"
    assert one([ma(r)["enc_in"] for r in train + fts], "inputs") == 1

    # steps per round
    fl = [r for r in train if r["kind"] == "fl" and len(r["clients"]) > 1]
    loc = [r for r in train if r["kind"] == "fl" and len(r["clients"]) == 1]
    cl5 = [r for r in train if r["kind"] == "central" and len(r["clients"]) == 5]
    cl6 = [r for r in train if r["kind"] == "central" and len(r["clients"]) == 6]
    assert fl and loc and cl5 and cl6 and len(fl) + len(loc) + len(cl5) + len(cl6) == len(train)
    assert one([sorted(r["clients"]) for r in fl + cl5], "clients") == sorted(CLIENTS)
    assert one([ta(r).get("aggregation_weighting") for r in fl], "aggregation") == "samples"
    assert one([ta(r).get("val_weighting") for r in fl + cl5 + cl6], "selection") == "samples"
    M.put("met/local/steps", comma(one([r["K"] for r in loc], "local steps")))
    M.put("met/fl/steps", comma(one([sum(r["client_steps"].values()) for r in fl], "FL steps")))
    for c in CLIENTS:
        M.put(f"met/fl/steps/{c}", rng([r["client_steps"][c] for r in fl]))
    assert one([ta(r).get("central_sampling") for r in cl5 + cl6], "CL sampling") == "pooled"
    M.put("met/cl/steps", comma(one([r["K"] * len(r["clients"]) for r in cl5], "CL steps")))
    M.put("met/clpool/steps", comma(one([r["K"] * len(r["clients"]) for r in cl6], "CL + pool steps")))
    assert one([ta(r).get("central_train_only") for r in cl6], "pool train only") == ["DFOUT_pool"]
    assert one([r["norm_from"] for r in fl + cl5 + cl6], "normalisation") == CLIENTS      # the pool is not in it
    df = [r for r in fl if ta(r).get("distill")]
    assert len(df) * 2 == len(fl)
    M.put("met/distill/steps", comma(one([ta(r)["distill"]["steps"] for r in df], "distill steps")))
    assert one([ta(r)["distill"]["precision"] for r in df], "precision") == "bf16"
    assert one([ta(r)["distill"]["pool"] for r in df], "pool") == ["DFOUT_pool"]
    assert one([ta(r)["distill"].get("weighting") for r in df], "teacher weights") == "samples"
    assert one([ta(r)["distill"].get("lr") for r in df], "distill lr") is None           # = the run's rate

    # finetuning: real1 (ABC4D) and realft (Flair, RT-CGM, SENCE)
    M.put("met/ft/epochs", str(one([r["epochs"] for r in fts], "ft epochs")))
    M.put("met/ft/steps", comma(one([r["steps_per_epoch"] for r in fts], "ft steps")))
    M.put("met/ft/patience", str(one([r["patience"] for r in fts], "ft patience")))
    assert one([r["frac"] for r in fts], "ft fraction") == 1.0
    assert one([r["norm_from"] for r in fts], "ft normalisation") == "source"
    assert sorted({r["target"] for r in fts}) == sorted(NEW)

    # the public Local models were trained in other campaigns: the same budget there
    for name, prefix in (("expLC", "locallc_"), ("real_local", "locallc_"), ("expArch", "localtgtD_"),
                         ("expArch2", "localtgtD_"), ("real_local6h", "localtgtD_")):
        _, rs = runs_of(name)
        pub = [r for r in rs if str(r.get("arm_id", "")).startswith(prefix)]
        assert pub, name
        for r in pub:
            got = (r["K"], r["rounds"], r["patience"], ta(r)["proposer_learning_rate"],
                   ta(r)["proposer_train_batch_size"], ta(r)["proposer_train_weight_decay"],
                   bool(ta(r).get("persist_client_opt")), ma(r).get("target"), da(r)["pred_len"],
                   json.dumps(da(r).get("history")))
            want = (loc[0]["K"], loc[0]["rounds"], loc[0]["patience"], lr, ta(loc[0])["proposer_train_batch_size"],
                    0.0, True, "delta", pred, json.dumps([[b1, k1], [b2, k2]] if prefix == "locallc_" else None))
            assert got == want, (name, r["id"], got, want)

    # statistics
    src = (REDO / "investigation" / "fedvar_rot_analysis.py").read_text(encoding="utf-8")
    M.put("met/boot/draws", comma(int(re.search(r"^B_DRAWS = (\d+)", src, re.M).group(1))))

    # data facts and the dataset table
    rows = []
    minlen = set()
    for c in CLIENTS + NEW:
        b = json.loads((REDO / "data" / "cohorts" / c / "build_stats.json").read_text(encoding="utf-8"))
        rot = json.loads((REDO / "data" / "cohorts" / c / "rotations.json").read_text(encoding="utf-8"))
        minlen.add(b["min_segment_len"])
        n = j["sets"][c]["patients"]
        assert n == rot["n_patients"], c
        ppr = j["sets"][c]["patients_per_rotation"]
        days = sum(b[s]["real_patient_days"] for s in ("train", "val", "test"))
        if (b.get("aid_patients") or {}).get("all"):
            assert not b["aid_patients"]["dropped"], c
            M.put(f"met/aid/{c}", str(len(b["aid_patients"]["all"])))
        if b.get("device_left_out"):
            gone = len(b["device_left_out"]["patients_without_any_reading_left"])
            M.put(f"met/dropped/{c}/source", comma(b["patients_in_source"] + gone))
        if rot["slow_sensor_patients"]:
            M.put(f"met/slow/{c}", str(rot["slow_sensor_patients"]))
        M.put(f"met/val/{c}", str(rot["n_val"]))
        rows.append(f"{c} & {'Client site' if c in CLIENTS else 'New site'} & {NOTE[c]} & "
                    f"{comma(n)} & {comma(round(days))} & {rng(ppr)} / {rot['n_val']} & "
                    f"{MET_ACCESS.get(c, 'public')} & \\cite{{{MET_CITE[c]}}} \\\\")
        if c == CLIENTS[-1]:
            rows.append("\\addlinespace")
    assert len(minlen) == 1
    M.put("met/minlen/hours", f"{minlen.pop() * step / 60:g}")
    pool = json.loads((REDO / "data" / "cohorts_h120" / "DFOUT_pool" / "pool_summary.json").read_text(encoding="utf-8"))
    people = {k.split(" (")[0]: v for k, v in pool["sources"].items()}
    assert set(people) == set(pool["real_days_by_source"]) == set(MET_POOL_NOTE)
    rows.append("\\addlinespace")
    for s in sorted(people, key=lambda s: -pool["real_days_by_source"][s]):
        rows.append(f"{s} & Public pool & {MET_POOL_NOTE[s]} & {comma(people[s])} & "
                    f"{comma(round(pool['real_days_by_source'][s]))} & -- & {MET_ACCESS.get(s, 'public')} & "
                    f"\\cite{{{MET_CITE[s]}}} \\\\")
    M.put("met/pool/dua", str(sum(MET_ACCESS.get(s) == "data use agreement" for s in people)))
    M.put("met/pool/public", str(sum(s not in MET_ACCESS for s in people)))
    (OUT / "tab_met_data.tex").write_text("\n".join(rows) + "\n", encoding="utf-8")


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
    # all nine cohorts together (abstract, 2026-12-15)
    M.put("data/all/patients", comma(sum(n for n, _ in tot.values())))
    M.put("data/all/days", comma(round(sum(d for _, d in tot.values()))))
    M.put("data/all/ncohorts", str(len(CLIENTS) + len(NEW)))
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
    # Finetuned rows (2026-12-10): realft.json for Flair, RT-CGM, SENCE, real1 for ABC4D.
    rf = json.loads((REDO / "results_runs_fl_realft" / "realft.json").read_text(encoding="utf-8"))

    def trained(row, s, h):
        if row.startswith("Local "):
            return j["rmse"].get(f"{h}|Local|{s}") if row[6:] == s else j["rmse"].get(f"{h}|{row}|{s}")
        if row.startswith("FT "):
            return rf.get(f"rmse|{h}|{row[3:]} ft|{s}", j["rmse"].get(f"{h}|{row}|{s}"))
        return j["rmse"].get(f"{h}|{row}|{s}")
    groups = [("Trained on client-site data", [f"Local {c}" for c in CLIENTS] + ["FedAvg", "CL"]),
              ("Trained on client-site data and the public pool", ["FedDF", "CL + pool"]),
              ("Federated and centralised models, finetuned at the new site", ["FT FedAvg", "FT CL", "FT FedDF", "FT CL + pool"]),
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
            if r.startswith("FT "):
                name = f"{r[3:]}, finetuned"
            rows.append(f"{name} & " + " & ".join(cells) + " \\\\")
    (OUT / "tab_master.tex").write_text("\n".join(rows) + "\n", encoding="utf-8")

    # --- Results session, block 2: single client-site models at the new sites, against the new site's own Local.
    # 2026-12-10: with intervals, from j["single"] (real1_analysis.py, single_block). "best" = the lowest of the
    # five on test, chosen again inside every bootstrap draw. Sites: the four new sites and pubmean (mean of Flair,
    # RT-CGM, SENCE). Keys: d/single/<h>/<label>/<site> with labels bestvsLocal, meanvsLocal, <arm>vsbest,
    # Local<C>vsLocal; single/<h>/bestname/<site>; single/<arm>/sigbest; single/sigbest; single/ncells(all).
    shared_arms = ["FedAvg", "CL", "FedDF", "CL + pool"]
    sig = {a: 0 for a in shared_arms}
    for h in HORIZONS:
        for s, d in j["single"][h].items():
            for lab, v in d["stats"].items():
                M.diff(f"d/single/{h}/{key(lab)}/{s}", [s] + list(v))
            if s == "pubmean":
                continue
            M.put(f"single/{h}/bestname/{s}", d["best"])
            single = {c: j["rmse"][f"{h}|Local {c}|{s}"] for c in CLIENTS}      # the same choice from the RMSE table
            assert min(single, key=single.get) == d["best"], (h, s)
            assert abs(single[d["best"]] - j["rmse"][f"{h}|Local|{s}"] - d["stats"]["best - Local"][0]) < 0.001
            for a in shared_arms:
                sig[a] += d["stats"][f"{a} - best"][2] < 0          # the interval lies below zero
    M.put("single/ncells", str(len(HORIZONS) * len(NEW)))
    M.put("single/ncellsall", str(len(HORIZONS) * len(NEW) * len(shared_arms)))
    for a in shared_arms:
        M.put(f"single/{key(a)}/sigbest", str(sig[a]))
    M.put("single/sigbest", str(sum(sig.values())))

    # --- Results session (2026-12-10), block 3: finetunes of the shared models on Flair, RT-CGM, SENCE (campaign
    # realft), compared with the 50-round Local models (author, 2026-12-10), and the 100-round check of those Locals.
    # Sources: results_runs_fl_realft/realft.json (investigation/realft_analysis.py) and
    #          results_runs_fl_real_local100/local100.json (investigation/local100_analysis.py).
    # Keys: ftrmse/<h>/<model>/<site>, d/ft/<h>/<label>/<site>, ft/new/..., d/l100/<h>/<label>/<site>, l100/...
    ft_sites = ["Flair", "RT-CGM", "SENCE"]
    for k, v in rf.items():
        p = k.split("|")
        if p[0] == "rmse":
            M.put(f"ftrmse/{p[1]}/{key(p[2])}/{p[3]}", mm(v))
        elif p[0] in HORIZONS:
            M.diff(f"d/ft/{p[0]}/{key(p[1])}/{p[2]}", [p[2]] + list(v))
    for h in HORIZONS:          # realft scored the start models again: the same values as real1
        for a in shared_arms:
            r1 = {x[0]: x for x in j["diff"]["new_vs_local_pub"][h][f"{a} - Local"]}
            for s in ft_sites + ["mean"]:
                assert abs(rf[f"{h}|{a} zs - Local|{s}"][0] - r1[s][1]) < 0.002, (h, a, s)
    cv = rf["conv"]
    M.put("ft/new/n", str(cv["n"]))
    M.put("ft/new/keptstart", str(cv["kept_start"]))
    M.put("ft/new/atcap", str(cv["at_cap"]))
    M.put("ft/new/epochsmedian", str(cv["epochs_median"]))
    M.put("ft/new/bestmedian", str(cv["best_median"]))
    # the Results text says that every run at the epoch cap started from FedAvg: check it against the export
    ftc = pd.read_csv(REDO / "results_runs_fl_realft" / "finetune.csv")
    ft_camp = json.loads((REDO / "campaigns" / "realft" / "campaign.json").read_text(encoding="utf-8"))["runs"]
    cap = {r["epochs"] for r in (ft_camp.values() if isinstance(ft_camp, dict) else ft_camp)
           if r["kind"] == "finetune"}
    assert len(cap) == 1, cap
    capped = ftc[ftc.val_by_epoch.str.split().str.len() - 1 == cap.pop()]     # epoch 0 is the start model
    assert len(ftc) == cv["n"] and len(capped) == cv["at_cap"], (len(ftc), len(capped))
    assert capped.source.str.contains("fedavg").all(), sorted(capped.run)
    cells = [(h, a, s) for h in HORIZONS for a in shared_arms for s in ft_sites]
    M.put("ft/new/ncells", str(len(cells)))
    # cells where finetuning lowered the error in all five rotations, and where the interval excludes zero
    M.put("ft/new/gain/all5", str(sum(rf[f"{h}|{a} ft - {a} zs|{s}"][3] == 5 and rf[f"{h}|{a} ft - {a} zs|{s}"][0] < 0
                                      for h, a, s in cells)))
    M.put("ft/new/gain/sig", str(sum(rf[f"{h}|{a} ft - {a} zs|{s}"][2] < 0 for h, a, s in cells)))
    M.put("ft/new/vsLocal/sig", str(sum(rf[f"{h}|{a} ft - Local|{s}"][2] < 0 for h, a, s in cells)))
    M.put("ft/new/vsLocal/all5", str(sum(rf[f"{h}|{a} ft - Local|{s}"][3] == 5 and rf[f"{h}|{a} ft - Local|{s}"][0] < 0
                                         for h, a, s in cells)))

    l100 = json.loads((REDO / "results_runs_fl_real_local100" / "local100.json").read_text(encoding="utf-8"))
    lr_ = l100["runs"]
    M.put("l100/n", str(lr_["n"]))
    M.put("l100/roundsmax", str(lr_["rounds_max"]))
    M.put("l100/kept50", str(lr_["kept_50"]))
    M.put("l100/at100", str(lr_["at_100"]))
    worst = (0.0, None, None)
    for k, v in l100.items():
        p = k.split("|")
        if p[0] in HORIZONS and p[1] == "Local 100 - Local 50":
            M.diff(f"d/l100/{p[0]}/Local100vsLocal50/{p[2]}", [p[2]] + list(v))
            if p[2] not in ("client", "new") and abs(v[0]) > abs(worst[0]):
                worst = (v[0], p[2], p[0])
    M.put("l100/maxabs", mm(abs(worst[0])))
    M.put("l100/maxabs/site", worst[1])
    M.put("l100/maxabs/h", worst[2])

    # --- Results session (2026-12-10), block 4: small and large sites, and checks behind "federated beats Local".
    # Author's definition: a site is small if it holds fewer than 5,000 patient-days of real CGM.
    small_days = 5000
    days = {}
    for c in CLIENTS + NEW:
        b = json.loads((REDO / "data" / "cohorts" / c / "build_stats.json").read_text(encoding="utf-8"))
        days[c] = sum(b[s]["real_patient_days"] for s in ("train", "val", "test"))
    small = [c for c in CLIENTS + NEW if days[c] < small_days]
    assert small == ["T1D-UOM", "ARISES", "ABC4D"], small       # the figures and the text name these three
    M.put("def/small/days", comma(small_days))
    M.put("def/small/n", str(len(small)))
    M.put("def/large/n", str(len(days) - len(small)))
    M.put("def/small/mindays", comma(round(min(days[c] for c in small))))
    M.put("def/small/maxdays", comma(round(max(days[c] for c in small))))
    M.put("def/large/mindays", comma(round(min(v for c, v in days.items() if c not in small))))
    big3 = [j["rmse"][f"30|Local|{c}"] for c in ("ReplaceBG", "WISDM", "CITY")]
    M.put("fl/big3/local30/min", mm(min(big3)))
    M.put("fl/big3/local30/max", mm(max(big3)))
    fed = ["FedAvg", "FedDF"]
    # client sites: (model, site, horizon) cells where the interval of "model minus Local" lies below zero
    cl = {(a, r[0], h): r for h in HORIZONS for a in fed for r in j["diff"]["client_vs_local"][h][f"{a} - Local"]
          if r[0] != "mean"}
    notsig = sorted(k for k, r in cl.items() if not r[3] < 0)
    assert notsig == [("FedAvg", "CITY", "120")], notsig         # the text names this one tie
    assert all(r[1] < 0 for r in cl.values())
    M.put("fl/client/ncells", str(len(cl)))
    M.put("fl/client/sig", str(len(cl) - len(notsig)))
    # the text also says: at ABC4D both federated models beat Local at every horizon as they are, FedAvg ties with
    # Local at the large new sites at 30 min, both are worse at 120 min, and after finetuning both beat Local at
    # every large new site and horizon
    assert all(r[3] < 0 for h in HORIZONS for a in fed for r in j["diff"]["new_vs_local"][h][f"{a} - Local"]
               if r[0] == "ABC4D")
    pub = {(a, h): {r[0]: r for r in j["diff"]["new_vs_local_pub"][h][f"{a} - Local"]}["mean"]
           for a in fed for h in HORIZONS}
    assert pub[("FedDF", "30")][3] < 0 and pub[("FedAvg", "30")][2] < 0 < pub[("FedAvg", "30")][3]
    assert pub[("FedAvg", "120")][2] > 0 and pub[("FedDF", "120")][2] > 0
    assert all(rf[f"{h}|{a} ft - Local|{s}"][2] < 0 for h in HORIZONS for a in fed for s in ft_sites + ["mean"])

    # Federated models against the Local models of the client sites, scored at the four new sites (point values:
    # differences of pooled RMSE). Keys ood/<h>/<model>/vslarge|vssmall|vsbest: mean over the four new sites of
    # the federated model minus the mean of the three large-site Local models, of the two small-site ones, and
    # minus the best of the five. ood/wins of ood/ncells: comparisons with a lower error for the federated model.
    large_c = [c for c in CLIENTS if c not in small]
    small_c = [c for c in CLIENTS if c in small]
    assert large_c == ["ReplaceBG", "WISDM", "CITY"] and small_c == ["T1D-UOM", "ARISES"]
    wins = ncells = 0
    for h in HORIZONS:
        for a in fed:
            acc = {"vslarge": [], "vssmall": [], "vsbest": []}
            for s in NEW:
                fa = j["rmse"][f"{h}|{a}|{s}"]
                loc = {c: j["rmse"][f"{h}|Local {c}|{s}"] for c in CLIENTS}
                wins += sum(fa < v for v in loc.values())
                ncells += len(loc)
                acc["vslarge"].append(fa - sum(loc[c] for c in large_c) / len(large_c))
                acc["vssmall"].append(fa - sum(loc[c] for c in small_c) / len(small_c))
                acc["vsbest"].append(fa - min(loc.values()))
                # the interval of "federated minus the best of the five" lies below zero (the text says "lost")
                assert j["single"][h][s]["stats"][f"{a} - best"][2] < 0, (h, a, s)
            for k2, v in acc.items():
                M.put(f"ood/{h}/{a}/{k2}", mm(sum(v) / len(v), True))
                M.put(f"ood/{h}/{a}/{k2}/abs", mm(abs(sum(v) / len(v))))
    assert wins == ncells, (wins, ncells)       # the text says "each of the five ... at every new site and horizon"
    M.put("ood/wins", str(wins))
    M.put("ood/ncells", str(ncells))

    # Federated models against their centralised references (second sub-subsection, point values of the paired
    # differences). The text says: CL had a lower error than FedAvg at every client site, new site and horizon,
    # the gap was widest at CITY, the mean gap was positive and smaller for FedDF and CL + pool, T1D-UOM is the
    # one site where it did not shrink, and distillation moved FedAvg more than the pool moved CL.
    gap = {}
    for g in ("client_vs_cl", "new_vs_cl"):
        for h in HORIZONS:
            for lab in ("FedAvg - CL", "FedDF - CL + pool", "FedDF - FedAvg", "CL + pool - CL"):
                for r in j["diff"][g][h][lab]:
                    gap[(lab, h, g if r[0] == "mean" else r[0])] = r[1]
    fa = {k: v for k, v in gap.items() if k[0] == "FedAvg - CL" and k[2] in CLIENTS + NEW}
    assert len(fa) == len(HORIZONS) * len(CLIENTS + NEW) and all(v > 0 for v in fa.values())
    M.put("cl/ncells", str(len(fa)))
    M.put("cl/FedAvg/behind", str(sum(v > 0 for v in fa.values())))
    for h in HORIZONS:
        assert max((v, k[2]) for k, v in fa.items() if k[1] == h)[1] == "CITY", h
        for g in ("client_vs_cl", "new_vs_cl"):
            assert 0 < gap[("FedDF - CL + pool", h, g)] < gap[("FedAvg - CL", h, g)], (h, g)
            assert gap[("FedDF - FedAvg", h, g)] < gap[("CL + pool - CL", h, g)] < 0, (h, g)
        grew = [s for s in CLIENTS + NEW if gap[("FedDF - CL + pool", h, s)] >= gap[("FedAvg - CL", h, s)]]
        assert grew == ["T1D-UOM"], (h, grew)
    # "most of the gap closed" at 30 min, "closed less" at 120 min
    for g in ("client_vs_cl", "new_vs_cl"):
        left = {h: gap[("FedDF - CL + pool", h, g)] / gap[("FedAvg - CL", h, g)] for h in HORIZONS}
        assert left["30"] < 0.25 and left["30"] < left["120"], (g, left)
    hrs = {a: sum(r["hours"] for r in conv[a]) / len(conv[a]) for a in ("FedDF LC", "FedAvg LC")}
    assert 1.7 < hrs["FedDF LC"] / hrs["FedAvg LC"] < 2.3, hrs      # "roughly doubled the compute"

    methods_block(M, j)          # Methods session: met/... keys and generated/tab_met_data.tex

    (OUT / "numbers.tex").write_text(
        "% generated by make_numbers.py: do not edit\n" + "\n".join(M.lines) + "\n", encoding="utf-8")
    print(f"wrote {len(M.lines)} macros and {len(list(OUT.glob('tab_*.tex')))} tables to {OUT}")


if __name__ == "__main__":
    main()
