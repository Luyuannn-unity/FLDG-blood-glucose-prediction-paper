# Writing guide for the new paper (`paper/fl_cgm/`)

For the author and for any new session that writes a section. It says where every number, fact and reference
lives. Written 2026-12-09. Paths are relative to the project root
(`Desktop/FLDG for blood glucose prediction/`).

## 1. Rules

- Target: npj Digital Medicine, Article. Order: Introduction, Results, Discussion, Methods. Abstract at most 150
  words, no subheadings. Title at most 15 words, no punctuation. Discussion has no subheadings.
- The author writes this paper together with Claude. Do not draft whole sections unasked. Agree the plan for a
  section, then go paragraph by paragraph. Quote text with its file and line number when discussing it.
- The text lives in `paper/fl_cgm/sections/`, one file per section: `abstract.tex`, `introduction.tex`,
  `results.tex`, `discussion.tex`, `methods.tex`, `statements.tex`, `tables.tex`. `main.tex` holds only the preamble,
  the macros and the order. The Introduction was redrafted on 2026-12-09. The other section files still hold the
  first draft, which is a quarry, not the plan: the author found it too bare and wants each section written fresh.
- Several sessions write at once, one section each (section 1a). Read 1a before you edit anything.
- Every citation gets an entry in `citation_checks/<section>.md` in the same turn (section 1b).
- No hand-typed numbers. Every number comes from `paper/fl_cgm/make_numbers.py` (section 3).
- The GitHub repo of `paper/` is PUBLIC. Pooled results only. Never put a per-patient number of ABC4D or ARISES in
  this folder, and never copy `perpatient_long.csv` or anything from `campaigns_backup/` here.
- Writing: simple words, short sentences, no semicolons, no em-dash asides.
- Cite Sun et al. (`sun2025multicontinental`, arXiv:2410.17933) as work this paper builds on.
- Terms used so far: "client sites" (the 5 cohorts that trained together) and "new sites" (the 4 that did not).
  The results files say "held-in" and "OOD" for the same things. Pick one pair with the author and define it once.
- CL is "centralised training" in the paper text (author, 2026-12-09). Do not write "pooled training", "pooled
  data" or "pooling" for it. "Pool" is reserved for the public data used by FedDF and CL + pool.

### 1a. Several sessions at once

The author runs one session per section at the same time. To keep them from overwriting each other:

- Ask the author which section you own. Edit only `sections/<your section>.tex` and
  `citation_checks/<your section>.md`. Do not edit another section's file, and do not edit `main.tex`.
- Shared files are `references.bib`, `make_numbers.py`, `generated/` and this guide. Change them with small edits
  to the part you need (the Edit tool). Never rewrite a shared file whole, and never run a script that reads a
  shared file and writes it back. If you are told a file changed on disk, read it again before you edit.
  - `references.bib`: add entries at the end. Search for the key first: another session may have added it.
  - `make_numbers.py`: add your keys or table in one small block, then rerun it. Do not rename or remove keys:
    other sections use them.
  - This guide: add to "Notes between sections" below. Do not rewrite other parts.
- Build into your own files so two builds do not collide:
  `latexmk -pdf -interaction=nonstopmode -jobname=build_<section> main.tex` in `paper/fl_cgm/`. It writes
  `build_<section>.pdf` (ignored by git). Do not use `-outdir`: BibTeX then picks up a wrong `references.bib`.
  Only rebuild the tracked `main.pdf` when the author asks.
- Give your labels a section prefix (`fig:res-...`, `tab:met-...`) so two sessions do not pick the same one.
- Commit only when the author asks. Stage your own files by name (`git add fl_cgm/sections/results.tex ...`),
  never `git add -A`. The repo also syncs with Overleaf: pull before you push.
- If you need a change in another section (a term, a number that moved, a table), write it under "Notes between
  sections". Do not make it yourself.

#### Notes between sections

(Add dated lines here: who needs what from which section.)

- 2026-12-09, Introduction: uses "client sites" and "new sites", "federated averaging", "federated distillation",
  "centralised training". It names FL once as "Federated learning (FL)". It promises these findings in its last
  paragraph, so Results must deliver them in this order: every joining site gains and small sites gain most,
  FedAvg falls short of centralised training and distillation closes the gap, new sites gain at short horizons and
  where data are scarce, 7-day context helps shared models more. It does not mention finetuning yet.
- 2026-12-09, Results (structure agreed with the author): one master table and one figure per subsection.
  - Table `tab:res-master` (body `generated/tab_master.tex`): rows = what a model trained on, columns = test site,
    cell = RMSE at 30 / 60 / 120 min. It is in `sections/tables.tex`. The labels `tab:rmse`, `tab:diffclient`,
    `tab:diffnew`, `tab:flcl` and `tab:context` no longer exist: do not reference them. Their bodies are still
    generated, for the Supplement.
  - Figures `fig:res-client`, `fig:res-new`, `fig:res-context`, drawn by `make_figures.py` into `figures/`
    (rerun it after `make_numbers.py` when results change). Differences from each site's own Local model.
  - Subsections: the federation, client sites, new sites (zero-shot first, finetuning after), context length
    (client sites only, a side finding). The order of findings the Introduction promises still holds.
  - Terms in Results: "shared models" = FedAvg, FedDF, CL, CL + pool. They are shown as two pairs: FedAvg with CL,
    FedDF with CL + pool. "Single-site model" = a Local model.
  - To settle with the author: the Introduction says "pooled training" for CL, and "pool" also names the public
    data of FedDF and CL + pool. Results says "CL" and "the public pool" for now.
- 2026-12-09, settled by the author (told to the Introduction session): CL is "centralised training", and "pool"
  is kept for the public distillation data. The Introduction is changed. The first-draft text in `abstract.tex`,
  `results.tex`, `discussion.tex`, `methods.tex` and `tables.tex` still says "pooled" for CL in places: each
  section's session should change it when it rewrites that section.
- 2026-12-09, Methods (rewritten from the code; author: write the whole section). For the other sections:
  - Author's rules for the Methods, which the other sections should follow too: do not single out Imperial, ARISES
    or ABC4D. Say what ran where. Access is a column of the dataset table: ARISES and ABC4D "proprietary", OhioT1DM
    "data use agreement", all others "public". No ethics text for the Imperial studies (their papers are cited). No
    account of faults during the run. Data and code availability belong to `statements.tex`, not to Methods.
  - New table `tab:met-data` (in `sections/methods.tex`, body `generated/tab_met_data.tex`): the nine cohorts and the
    eight pool datasets, with where each was used, people, patient-days, test / validation people, access and
    reference. It covers everything in `tab:data` (`sections/tables.tex`). To the owner of `tables.tex`: drop
    `tab:data` and point `Table~\ref{tab:data}` in Results at `tab:met-data`, or tell the Methods session to cut
    the cohort rows. The author decides.
  - New table `tab:met-models`: per model the training data, steps per round, optimiser state and where it trained.
  - The two Methods tables are floats inside `methods.tex`, so in a draft build they take numbers 1 and 2 and the
    Results tables become 3 and 4. When the paper is assembled, move them into `tables.tex` after the Results tables.
  - New macros `\V{met/...}` (settings of the run, read from `redo_imperial/campaigns/real1/campaign.json` by
    `methods_block` in `make_numbers.py`, which fails if a setting differs between runs). Examples: `met/fl/steps`,
    `met/fl/steps/<cohort>`, `met/distill/steps`, `met/rounds`, `met/patience`, `met/boot/draws`. Use them instead
    of typing a setting.
  - Facts that other sections state and the code does not support as written:
    - Results L14-15 "sent back model weights and pooled scores": sites returned counts and error sums per test
      person, not pooled scores only.
    - Results L15 and Introduction L47 "never left Imperial": processed copies of ARISES and ABC4D are on the UCL
      PC that built the bundles. True as written: in the run, only Imperial's machines read them.
    - Results L18 "The run trained 125 models": 125 is the number of runs, which includes 30 statistics jobs, 5
      persistence jobs and 20 scoring jobs of models trained elsewhere.
    - RT-CGM is two trials (322 + 129 people). Cite both: `jdrf2008rtcgm`, `jdrf2009rtcgm`.
  - New bib keys (end of `references.bib`): `pratley2020wisdm`, `laffel2020city`, `jdrf2008rtcgm`, `jdrf2009rtcgm`,
    `sence2021cgm`, `mcvean2023clver`, `weinstock2016shd`, `jaeb_ctr3`, `zhao2023shanghai`,
    `dubosson2018d1namo`, `kingma2014adam`. The key `sence_tbd` of the first draft does not exist.
  - Checked against the MetaboNet paper (the author's `metabonet.pdf` in the project root, read in full,
    2026-12-09). CTR3 is cited as the Jaeb dataset, as MetaboNet cites it (author's correction). MetaboNet's Table 1
    agrees with our people counts for ReplaceBG, Flair, T1D-UOM, HUPA-UCM, ShanghaiT1DM and OhioT1DM, and marks
    OhioT1DM "DUA-restricted". For the owner of `statements.tex`: Jaeb's terms of use ask for an attribution
    sentence in any publication that uses a Jaeb dataset (ReplaceBG, Flair, WISDM, CITY, SENCE, RT-CGM, CLVer, SHD,
    CTR3). The wording is on each dataset's download page and in its Read Me file.
  - Author, 2026-12-09: the UCL ethics line in Methods is correct, and the ABC4D reference (`abc4d_nct`) is fine.

- 2026-12-09, Discussion (second draft, plan agreed with the author; `citation_checks/discussion.md`):
  - Seven paragraphs: summary, who gains, averaging against distillation, a rule for new sites, context length,
    limits, close. Author's choices: say that the gain at large sites is small. No MLDG. No account of faults.
    Hypoglycaemia and error grids stay a limit. No comparison with RMSE published by others (what was read is kept
    at the end of `citation_checks/discussion.md`).
  - It waits on two results, marked as TODO in the text: the finetunes on Flair, RT-CGM and SENCE (paragraph 4) and
    the 100-round Local check (paragraph 5). Whoever adds them to Results: tell the Discussion session.
  - It leans on Results for "the shared models beat a borrowed single-site model". At Flair, RT-CGM and SENCE that
    comparison still has no interval (Results TODO). If it fails there, the Discussion sentence must change.
  - It needs the cohort ages (SENCE 2 to 7, no client cohort with young children). To Methods: are the ages of
    T1D-UOM and ARISES in `tab:met-data` or its sources?
  - Build without perl: `latexmk` fails on this PC (MiKTeX finds no perl). Use `pdflatex -jobname=build_<section>
    main.tex`, `bibtex build_<section>`, then `pdflatex` twice.

- 2026-12-10, runs (for Results and Discussion): the finetune experiment `realft` is done. Numbers:
  `redo_imperial/results_runs_fl_realft/summary_realft.md` and `realft.json` (`investigation/realft_analysis.py`,
  5 rotations, test RMSE on real targets, CIs over rotations then patients). Mean of Flair, RT-CGM, SENCE at
  30 / 60 / 120 min, finetuned minus the site's own Local: FedAvg -0.38 / -0.36 / -0.31, FedDF -0.70 / -0.69 /
  -0.59, CL -0.59 / -0.59 / -0.51, CL + pool -0.62 / -0.62 / -0.55. Not yet in `make_numbers.py`: no macros exist
  for it. Limits to state: 5 of 60 finetunes ran to the 50-epoch cap (FedAvg on RT-CGM at 4 seeds, FedAvg on
  SENCE at 1), and the Local models it is compared with are being extended to 100 rounds (`expLC100`,
  `real_local100`, running), so "minus Local" may move a little. ABC4D was not finetuned here (real1 did that:
  all 15 kept the start model).

- 2026-12-10, runs (for Results and Discussion): the 100-round check of the 7-day Local models is done. Numbers:
  `redo_imperial/results_runs_fl_real_local100/summary_local100.md` and `local100.json`
  (`investigation/local100_analysis.py`). 23 Local runs that had used all 50 rounds were continued with patience
  5. All stopped by round 63 and 10 kept their 50-round model. Test RMSE on real targets, 100 minus 50 rounds, at
  30 / 60 / 120 min: mean of ReplaceBG, WISDM, CITY -0.02 / -0.02 / -0.01, mean of Flair, RT-CGM, SENCE -0.02 /
  -0.02 / -0.01, and 0.05 at most at one site (RT-CGM, 30 min). No comparison with Local changes sign. One interval on a mean now touches 0: FedDF zero-shot minus Local at the new sites at 60 min, -0.11 [-0.20, -0.01] with the 50-round Locals, -0.09 [-0.18, +0.00] with the 100-round ones. So the
  paper can keep the 50-round Locals and state this check in one sentence. This replaces the "may move a little"
  caveat in the note above. Not yet in `make_numbers.py`.

- 2026-12-10, for Methods (author: say the Local models were trained to convergence). What holds: the 7-day
  Locals did (the check above), and every Imperial Local stopped early (ARISES after 11 to 15 rounds, ABC4D
  after 18 to 26). What is not shown: the 6-h Locals were not extended, and 8 of the 20 at ReplaceBG, WISDM,
  CITY and T1D-UOM ran all 50 rounds (ReplaceBG seeds 42 to 45, WISDM seeds 42, 43, 44, 46. Best round 50 for
  ReplaceBG seeds 43 and 44). The reported Local numbers are the 50-round ones, so do not write a bare
  "until convergence". Suggested sentence after `sections/methods.tex` line 120, numbers as macros: "The
  7-day Local models that used all 50 rounds were trained on, for up to 100 rounds. All stopped by round 63
  and their test error changed by at most 0.05 mg/dL." Not yet agreed with the author.

- 2026-12-10, Results (finetunes added; author: use the 50-round Local models as the comparison):
  - New subsection after the new-sites one: "After finetuning, shared models beat Local at the large new sites at
    every horizon", with Figure `fig:res-ft` (`figures/fig_res_ft.pdf`: each shared model before and after
    finetuning at Flair, RT-CGM, SENCE, against the site's own Local). The context figure is now the fourth figure.
  - `tab:res-master` has a new group of four rows, "Shared models, finetuned at the new site". Values only in the
    new-site columns. At ABC4D they repeat the shared model (every finetune there kept the start model).
  - The 100-round check of the Local models is stated once, at the end of the client-sites subsection. All numbers
    in the paper stay with the 50-round Local models.
  - New macros (`make_numbers.py`, Results block 3): `\V{ftrmse/<h>/<model>/<site>}` (models `Local`, `FedAvgzs`,
    `FedAvgft`, `CLpoolft`, ...; sites Flair, RT-CGM, SENCE, mean), `\DCI{ft/<h>/<label>/<site>}` (labels such as
    `FedDFftvsLocal`, `FedDFftvsFedDFzs`, `FedDFftvsCLpoolft`, `FedAvgftvsCLft`), `\V{ft/new/n}`, `ft/new/atcap`,
    `ft/new/keptstart`, `ft/new/gain/all5`, `ft/new/vsLocal/sig`, `ft/new/ncells`, and for the 100-round check
    `\DCI{l100/<h>/Local100vsLocal50/<site>}` (sites incl. `client`, `new`), `\V{l100/n}`, `l100/roundsmax`,
    `l100/kept50`, `l100/maxabs`.
  - To Discussion: both of your TODOs can be filled now. Finetuning removed the loss at two hours (FedDF finetuned
    minus Local at 120 min, mean of the three sites: `\DCI{ft/120/FedDFftvsLocal/mean}`), and every finetuned shared
    model beat the site's own Local in all 36 site x horizon x model cases. The 100-round check changed a Local
    model's test error by 0.05 mg/dL at most.
  - To Methods: the TODO on the realft finetunes (about line 149 of `methods.tex`) can go. 5 of 60 runs used all
    50 epochs, all from FedAvg.
  - To Introduction: Results now has a finetuning finding that the last paragraph does not promise.
  - Done in Results, as the Methods note asked: "pooled scores" is now "test scores", "never left Imperial" is now
    "In the run, only Imperial's machines read ARISES and ABC4D", and "trained 125 models" is now "had 125 jobs for
    training, scoring and statistics".

- 2026-12-10, Results (intervals for the borrowed single-site models, author's request):
  - `redo_imperial/investigation/real1_analysis.py` has a new block `single_block` and `real1_analysis.json` a new
    key `single` (no existing number changed: it uses its own random stream). At each new site: each of the five
    single client-site models minus the site's own Local, the best of the five minus Local, the mean of the five
    minus Local, and each shared model minus the best. The best is chosen on test, so it is chosen again inside
    every bootstrap draw and the interval covers the choice.
  - Macros: `\DCI{single/<h>/<label>/<site>}` with labels `bestvsLocal`, `meanvsLocal`, `FedAvgvsbest`,
    `FedDFvsbest`, `CLvsbest`, `CLpoolvsbest`, `LocalReplaceBGvsLocal` (and the other four cohorts), sites ABC4D,
    Flair, RT-CGM, SENCE, `pubmean`. Counts: `\V{single/sigbest}` of `\V{single/ncellsall}`. The macros
    `single/<arm>/winsbest` and the plain `\V{single/<h>/...vsLocal/...}` values are gone.
  - Figure `fig:res-new` now draws these intervals.
  - To Discussion: your open point is closed. Every shared model beat the best borrowed single-site model at every
    new site and horizon, with the interval below zero in all 48 cases (4 models x 4 sites x 3 horizons).
  - To Methods: the statistics paragraph should say how the best single-site model is handled (chosen on test,
    chosen again in each of the 2,000 draws).

- 2026-12-10, Results (first subsection rewritten with the author):
  - New title: "Five client sites trained together, and four new sites tested the result". It is a design
    subsection with no finding. It defines the three kinds of data (client sites, new sites, the public pool), the
    five models and the scoring. FedAvg, FedDF and CL are spelled out there at first use and abbreviated after.
  - Author: no design figure of our own, Results points at the Methods instead. It now cites `tab:met-data` and
    `tab:met-models`. `tab:data` is removed from `sections/tables.tex`: do not reference it. If the Methods gets a
    design figure, tell the Results session its label.
  - The run-size numbers (jobs, tasks, GPU-hours: `\V{run/runs}`, `run/tasks`, `run/taskhours`) and the server
    details are no longer in Results. To Methods: take them if you want them.

- 2026-12-10, term change by the author (told to the Results session): say "federated models", not "shared
  models". In Results "federated models" means FedAvg and FedDF only. CL and CL + pool are "centralised models"
  (the references of the two federated models), because they are not federated. Where a sentence covers all four,
  Results says "the federated and centralised models" or "all four models". Results, `tables.tex` and the master
  table are changed. Still saying "shared model(s)": `abstract.tex` (lines 12-13), `introduction.tex` (39, 51, 52),
  `discussion.tex` (17, 18, 27, 43, 53, 63, 64, 74) and `methods.tex` (16, 87, 118, 125, 135, 145, 152, 187, 216).
  Each section's session should change it. Take care in each sentence whether CL is meant too. In Methods, "the
  current shared model" inside FedAvg is the global model of a round: that session decides its word.

- 2026-12-10, Results (second subsection, with the author):
  - It is now "Federated learning beats local training and approaches centralised training", with two
    sub-subsections: "Federated models beat Local models, and small sites gain most" (client sites and new sites)
    and "FedAvg falls short of centralised training, and distillation closes the gap" (old text, not yet gone
    through). Whether npj Digital Medicine allows a third heading level in Results is NOT checked (the guidelines
    page asked for a sign-in). If it does not, turn the two into subsections.
  - Author's definition: a site is small if it holds fewer than 5,000 patient-days of CGM. Small: T1D-UOM, ARISES,
    ABC4D (549 to 3,570). Large: the other six (18,526 or more). Macros `\V{def/small/days}`, `def/small/mindays`,
    `def/small/maxdays`, `def/large/n`, `def/large/mindays`. `make_numbers.py` fails if the grouping changes.
  - Author's rule for Results text: quote differences without the interval (`\D{...}` or `\DA{...}`, not
    `\DCI{...}`). The figures carry the intervals. `make_numbers.py` block 4 asserts each claim that the text makes
    about an interval (29 of 30 client cells below zero, the tie of FedAvg at CITY at 120 min, and so on).
  - The new-sites and finetuning subsections now repeat part of the first sub-subsection. To be settled with the
    author when those subsections are gone through.

- 2026-12-10, Results (author's correction to the first sub-subsection): two Local baselines must be kept apart.
  - The Local models of the five CLIENT sites (the author's "held-in Local"). The first sub-subsection compares the
    federated models with these only: at the client site itself, and at the four new sites, where a client-site
    Local model is a model borrowed from another population.
  - The Local models that the NEW sites trained for themselves. They belong to the later subsections (does a new
    site gain, finetuning).
  - New macros for the first kind at the new sites (point values, no interval): `\V{ood/<h>/<FedAvg|FedDF>/vslarge}`,
    `vssmall`, `vsbest` (mean over the four new sites of the federated model minus the mean of the three large-site
    Local models, of the two small-site ones, and the best of the five), each with `/abs`, and `\V{ood/wins}` of
    `\V{ood/ncells}`.

- 2026-12-10, Results (second sub-subsection, "FedAvg falls short of CL, and distillation closes most of the gap"):
  - Author: write "local model" with a small l, not "Local model". Done in `sections/results.tex`,
    `sections/tables.tex` and the axis labels of the figures. A bare "Local" in running text became "the local
    model". Table and legend labels that start with the word keep the capital. **The abstract, Introduction,
    Methods and Discussion still write "Local": their sessions should change it.**
  - This part compares each federated model with its centralised reference (FedAvg with CL, FedDF with CL + pool),
    at the client sites and at the new sites, with no intervals in the text. Numbers at 30 min, mean of the five
    client sites / the four new sites: FedAvg minus CL +0.29 / +0.24 (CL better in 27 of 27 site and horizon
    cells), FedDF minus CL + pool +0.02 / +0.02. At 120 min: +0.19 to +0.09 and +0.17 to +0.08. T1D-UOM is the one
    site where the gap did not shrink (30 min: +0.13 to +0.25).
  - New macros: `\V{cl/ncells}`, `\V{cl/FedAvg/behind}`. The rest are the existing `\DA{client_vs_cl/...}` and
    `\DA{new_vs_cl/...}`. `make_numbers.py` asserts each claim (block "Federated models against their centralised
    references").
  - The sentence on the two pairs was removed from the new-sites subsection, because this part now says it.

- 2026-12-10, Results (the rest of the section, author's word):
  - **No interval anywhere in the text of Results.** Every `\DCI{...}` became `\D{...}` (signed point value). The
    figures and their captions keep the 95 % intervals. The Discussion still prints intervals: its session decides.
  - The new-sites subsection is now "Zero-shot performance of the federated models at new sites". "Zero-shot" is
    defined there once (the model is used as it is, with no training at the new site) and replaces "without
    retraining" in Results. Its baseline is the local model that the new site trained for itself.
  - Order of the subsections: zero-shot, finetuning, context length.
  - The context subsection ends with why it is reported: a reference for others who build federated forecasting
    models (a longer history helped federated training more than local training in our experiments).

- 2026-12-10, Results (the author's cuts, commit 09b006d, merged in 5055fcb). No longer in Results:
  - the paragraph on the 100-round check of the local models (the `l100/...` macros still exist),
  - "The starting model counted as a candidate, so finetuning could not make a model worse on validation",
  - "The six-hour models were not scored at the new sites, so this finding holds for client sites only".
  A section that needs one of these must say it itself (Methods or Discussion).
  **The 100-round check stays out of the paper for now (author, 2026-12-10: nothing moved).** The Discussion
  should not lean on it. The results stay in `redo_imperial/results_runs_fl_real_local100/summary_local100.md`.
- 2026-12-10, Discussion (rewritten with the author, paragraph by paragraph):
  - Order: 1 summary of four findings, 2 FL against training alone (own patients, and patients from other sites),
    3 what a federated model means for a new site (small site: use it as it is. Large site: finetune it), 4 how FL
    approaches centralised training (FedAvg short, FedDF level with CL, the cost of distillation), 5 context length
    (short, points at Fig. `fig:res-context`), 6 limits, 7 a short close.
  - No intervals and no limits inside the findings (author). It uses "federated models", "centralised models" and
    "local model". The 100-round check is not mentioned. No `\todo` is left.
  - It frames CL as "the upper bound for FL" and says FedDF was "level with CL" (within 0.07 mg/dL of CL at 30
    minutes and two hours, client and new sites). Abstract and Introduction should use the same framing.
  - **For the Introduction and the Abstract:** the Discussion now names four findings, and the second is new: a
    site outside the federation gains too, by using the model as it is (small site) or by finetuning it (large
    site). The Introduction does not promise this yet.
  - Dropped on the author's word: the T1D-UOM exception to distillation, the ABC4D finetuning limit, the guess
    about why two-hour forecasts transfer worse, and any note that ARISES and ABC4D come from one centre.

- 2026-12-10, Methods (shortened with the author: less detail, more figures):
  - Three diagrams, as TikZ sources in `figures/src/fig_met_*.tex`, built by `make_method_figures.py` (run it after
    `make_numbers.py`, with pdflatex on the path; `--png DIR` for copies to look at). Every number in them is a
    `\V{...}` macro. Labels: `fig:met-sites` (**changed later the same day, see the last bullet of this block**),
    `fig:met-model` (the seven-day model), `fig:met-train` (a FedAvg, b FedDF,
    c CL, d CL + pool). Colours as in the Results figures: blue client-site data, orange the public pool. Aqua is
    new sites.
  - Tables: `tab:met-data` lost its "Used at" column and its group column now says Client site / New site /
    Public pool. New `tab:met-settings` (model and training settings). `tab:met-models` lost its "Trained at"
    column. In a draft build the Methods tables are Tables 1 to 3 and the Methods figures are Figures 5 to 7.
  - Author's term: the group is the **public pool**, not "pool". The model name "CL + pool" is unchanged.
  - Methods now says "federated models" (FedAvg, FedDF), "centralised references" (CL, CL + pool) and "local model".
  - Cut from the Methods text on the author's word. A section that needs one must say it itself: the cohort
    descriptions (table only), the 15-minute sensors, flags and causal inputs, the off-grid rule, how the
    normalisation was computed across sites, the order of batches, what a task is, the GPUs, the size of the run,
    and that weights repeat only on the same GPU type. The model text covers the seven-day model. The six-hour
    model has one sentence. The 100-round check is not mentioned.
  - What ran where is now one paragraph ("Federated system") and `fig:met-sites`: three institutions, the datasets
    each held, CL and CL + pool at Imperial on copies of the public client sites and the public pool, distillation
    at UCL.
  - To Discussion (your question on ages): `tab:met-data` has short population labels only. T1D-UOM and ARISES are
    "UK, adults". No ages are given for them.
  - Not checked: npj's limit on display items. The paper now has 7 figures and 4 tables.
  - Later the same day (author): `fig:met-sites` shows the federation only. A server box that holds the public
    pool, and five clients, each with its one dataset: UCL A (ReplaceBG), UCL B (WISDM), UCL C (CITY), Newcastle
    (T1D-UOM), Imperial (ARISES). No new site and no copy for centralised training is drawn. **To Results: it is
    no longer a figure of the three groups of data. Cite `tab:met-data` for the groups.** The Methods text now
    says the server was run by UCL, held the public pool and ran the distillation step (in the run the server
    role was two UCL machines: a rented coordination machine and the GPU machine with the pool).

- 2026-12-10, author's change across sections: **the paper now puts T1D-UOM at UCL and WISDM at Newcastle.**
  - Changed: `sections/results.tex` L17, `sections/methods.tex` L249-250, `figures/src/fig_met_sites.tex` (now
    UCL A ReplaceBG, UCL B CITY, UCL C T1D-UOM, Newcastle WISDM, Imperial ARISES; PDF rebuilt), `HOLDER` in
    `make_numbers.py` (`generated/tab_data.tex`). The figure description in the Methods block above is the old one.
  - **This does not match the run.** In `real1` Newcastle's machine held T1D-UOM and the UCL machines held WISDM
    (`redo_imperial/REAL_RUN/README.md` lines 32 and 71, and section 2 below, which is kept as the record of the
    run). The author was told. No number depends on it. Any session that writes where a dataset was held should
    ask the author which version to use.

- 2026-12-15, wording pass across all sections (supervisor's and author's comments, accepted by the author):
  - Authors: eight, with Nick Oliver (Imperial, Department of Metabolism, Digestion and Reproduction). The author
    block sits in a `\parbox` so long affiliations wrap.
  - Abstract rewritten, 150 words: exact terms (RMSE, hypo- and hyperglycaemia, ensemble distillation, finetuning),
    one RMSE pair at ARISES, data size as patient-days first. New macros `data/all/days`, `data/all/patients`,
    `data/all/ncohorts` (the nine cohorts, public pool not counted). It now names the finetuning finding and leaves
    out context length.
  - Supervisor: stress that the Imperial data cannot be shared. New paragraph under "Federated system" in Methods.
    This replaces the earlier rule not to single out Imperial, ARISES or ABC4D. Still open: the UCL copies of
    ARISES and ABC4D (Methods note above), and the Data availability text ("access through Imperial").
  - Repetition cut. The best borrowed local model at new sites is compared only in the zero-shot subsection. Two
    interpretations stay in the Discussion only. Methods defines the sites and rotations once. The Discussion keeps
    only the numbers its argument needs. Captions no longer repeat axis labels and legends.
  - Introduction and abstract say "federated models", not "shared models".

### 1b. Citation checks

The author checks every citation by hand. `citation_checks/` holds one file per section with every cited
sentence, the claim each citation must carry, a short quote from the source and how far it was checked. Its
`README.md` has the format and the rules. In short:

- No citation goes into the paper without an entry there, written in the same turn.
- No reference from memory. Metadata from the Crossref API or the publisher. Read at least the abstract.
- Grade the fit honestly: `good`, `loose` or `check`. List uncited claims and claims that rest on our own results.
- Short quotes only (public repo).

`citation_checks/introduction.md` is done (30 references) and shows the level of detail expected.

## 2. What the paper reports

One real federated run, campaign `real1` (2026-12-02 to 2026-12-05): 125 runs, 7,133 tasks, no failed run at the end.

- Client sites: ReplaceBG, WISDM, CITY (run on the UCL group's two PCs), T1D-UOM (Newcastle, on a cloud GPU run by the
  Newcastle partner), ARISES (Imperial, on its computing cluster, private).
- New sites: ABC4D (Imperial, private), Flair, RT-CGM, SENCE (public).
- Models: Local, FedAvg, FedDF, CL, CL + pool. Each with 7 days of context ("LC") and with 6 hours ("6h").
- Seeds 42 to 46 = test rotations 0 to 4. Every person is a test person once.
- Horizons 30, 60, 120 min. Test RMSE on real targets.

Open point for the author: how to describe the sites honestly. Four of the five client cohorts are public datasets
placed at partner sites. Only ARISES and ABC4D are private hospital data.

## 3. Numbers: how they reach the paper

```
redo_imperial/results_runs_fl_real1/   (fl/export.py + investigation/real1_analysis.py)
        |
        v   python paper/fl_cgm/make_numbers.py      (needs pandas; the fl_bg env has it)
paper/fl_cgm/generated/numbers.tex   macros
paper/fl_cgm/generated/tab_*.tex     table bodies
```

Macros in `main.tex`:

| Macro | Gives | Example |
|---|---|---|
| `\R{h/model/set}` | RMSE | `\R{30/FedDF/ARISES}`, `\R{120/Local/clientmean}` |
| `\D{group/h/label/site}` | paired difference | `\D{client_vs_local/30/FedDFvsLocal/ARISES}` |
| `\DCI{...}` | difference with 95 % CI | same key |
| `\DA{...}` | absolute value of the difference | same key |
| `\DK{...}` | rotations with the same sign, k/5 | same key |
| `\V{key}` | anything else | `\V{data/ARISES/patients}`, `\V{run/tasks}` |

- Label keys drop spaces, write " - " as `vs` and " + pool" as `pool`: "CL + pool - Local" is `CLpoolvsLocal`.
- Models: `Persistence`, `Local`, `FedAvg`, `FedDF`, `CL`, `CLpool`, the same with `6h`, `FTFedAvg`, `FTFedDF`,
  `FTCL`, and single-cohort models `LocalReplaceBG`, `LocalWISDM`, `LocalCITY`, `LocalT1D-UOM`, `LocalARISES`.
- Sets: the 9 cohort names, `clientmean`, `newmean`. In difference keys the mean is `mean`.
- Difference groups: `client_vs_local`, `client_vs_local_pub` (4 public clients), `client_vs_local_big3`,
  `new_vs_local`, `new_vs_local_pub` (3 public new sites), `client_vs_cl`, `new_vs_cl`, `abc4d_ft`,
  `single_on_arises`, `single_on_abc4d`, `lc_vs_6h`, `vs_local_6h`, `lc_vs_6h_big3`, `vs_local_6h_big3`.
- Other keys: `data/<cohort>/patients|days`, `data/client|new/patients|days`, `pool/days|patients|nsources`,
  `model/params`, `model/params6h`, `run/runs|tasks|taskhours`, `conv/...`, `ft/abc4d/n|kept`.
- A missing key prints in red as `??key`. To see every key: open `generated/numbers.tex`.
- To add a number: add it to `make_numbers.py`, rerun, use the macro. If the number is not in
  `real1_analysis.json`, add it to `redo_imperial/investigation/real1_analysis.py` first (code lane).

Build: in `paper/fl_cgm/` with MiKTeX on the path (`C:\Users\luyua\AppData\Local\Programs\MiKTeX\miktex\bin\x64`).
With several sessions running, use your own job name (section 1a). `latexmk -pdf main.tex` rebuilds the tracked
`main.pdf`.

## 4. Results: where to read them

| Need | File |
|---|---|
| Every table of the real run, readable | `redo_imperial/results_runs_fl_real1/summary_real1.md` |
| The same as data | `redo_imperial/results_runs_fl_real1/real1_analysis.json` |
| Script behind both, CI method | `redo_imperial/investigation/real1_analysis.py` |
| Per-run metrics, all subsets | `results_runs_fl_real1/metrics_long.csv` (subsets: all, real, hypo, hyper, falling) |
| Validation curves per round | `results_runs_fl_real1/rounds.csv` |
| Run list, task times, sites | `results_runs_fl_real1/runs.csv`, `tasks.csv` |
| Hypo and Clarke counts (not summarised yet) | `results_runs_fl_real1/hypo_long.csv`, `clarke_long.csv` |
| PRIVATE, never in the paper folder | `results_runs_fl_real1/perpatient_long.csv`, `redo_imperial/campaigns_backup/real1/` |

Sections of `summary_real1.md`: test sets (line 7), RMSE by set (21), single-cohort models (40), client vs Local
(52), 4 public clients (81), 3 large clients (110), new sites vs Local (139), 3 public new sites (168), federated vs
centralised on clients (197) and on new sites (229), ABC4D finetunes (261), ARISES and ABC4D vs single-cohort models
(302, 343), 7-day vs 6-h (390), convergence (512), finetune epochs (539).

Earlier result sheets with charts (Claude Docs, private): real numbers
https://claude.ai/artifact/H5Dg7JcqZqCaMZQHikcHj9 , the older one with invented Imperial numbers
https://claude.ai/artifact/2FbXYMmJHzhVby4o75CHWf . The chart scripts of the first are kept in
`redo_imperial/report/real1_sample_paper/`. The paper has no figures yet.

### Results still to come

| What | Where | State on 2026-12-09 |
|---|---|---|
| Finetunes of real1's models on Flair, RT-CGM, SENCE (60 runs) | `redo_imperial/campaigns/realft` | running. No analysis script yet. Then export with `fl/export.py --campaign campaigns/realft` |
| 100-round check of the public 7-day Local models (23 runs, patience 5 after round 50) | `campaigns/expLC100`, `campaigns/real_local100` | staged, starts after the finetunes. No analysis script yet |

Current state of both: `redo_imperial/STATUS.md`, "Machines" (top entry). Decisions: `DECISIONS.md` 2026-12-09.

### Experiments outside real1 (Supplement material)

They used 3 seeds, the 4 public clients without ARISES, and the OLD public pool (before OhioT1DM was added). Do not
pair their numbers with real1's. Say so wherever one is shown (`DECISIONS.md` 2026-12-03).

| Topic | Summary file under `redo_imperial/` |
|---|---|
| FedDF control: server trains on the pool's readings | `results_runs_fl_expLCDL/summary_lcdl.md` |
| FedDF steps and precision (2,000 / 5,000 / 10,000) | `results_runs_fl_expDFS/summary_dfs.md` |
| FedBE, FedMA | `results_runs_fl_expBEMA/summary_bema.md` |
| Ensembles, CL + pool | `results_runs_fl_expENS/summary_ens.md` |
| 7-day context first tested | `results_runs_fl_expLC/summary_lc.md`, `results_runs_fl_expLCDF/summary_lcdf.md` |
| Finetuning with the 6-h model | `results_runs_fl_expDFT/summary_dft.md` |
| Model size, tokens, target | `results_runs_fl_expBig/summary_expBig.md`, `results_runs_fl_expArch_3seeds/summary_arch.md` |
| MLDG equal to FedAvg | `mldg_search/README.md`, `results_runs_fl_fedvar1/summary_rotations.md` |
| One line per experiment, with status | `EXPERIMENTS.md` |

## 5. Methods: where the facts are

| Topic | Source |
|---|---|
| The run as built: arms, budgets, who ran what | `redo_imperial/REAL_RUN/README.md` |
| Why each choice was made, with dates | `redo_imperial/DECISIONS.md` (2026-11-30 to 2026-12-09 for the real run) |
| Builder of the run, with its checks | `redo_imperial/REAL_RUN/code/make_real.py`, `make_local.py`, `make_realft.py`, `extend_local100.py` |
| Exact settings of any run | `campaigns_backup/real1/campaign.json` (private folder, read only) |
| Cohort table, patient-days, data rules | `redo_imperial/REAL_RUN.md` section 2. Counts: `data/cohorts/<cohort>/build_stats.json`, `rotations.json` |
| Data pipeline | `data/build_cohorts.py`, `data/build_diadata.py` (WISDM, CITY, SENCE, RT-CGM), `data/make_rotations.py`, `data/make_h120.py` |
| Data checks and known issues | `redo_imperial/report/data_review_2026-11-09.md`, `STATUS.md` "Facts and limitations to state in the paper" |
| Public pool for FedDF and CL + pool | `data/make_dfout.py`, `data/add_ohio_pool.py`, `data/cohorts_h120/DFOUT_pool/pool_summary.json` |
| Model | `code/templates/time_series_prediction/glucose_prediction_gpformer/model/gpformer_model.py` |
| 7-day history tokens (the docstring is the description) | same folder, `history_gpformer.py`. Test: `tests/test_history.py` |
| Training step, distillation, CL, finetune loops | `fl/tasks.py` |
| Rounds, aggregation, model selection, early stop | `fl/state.py` |
| Scoring, subsets, real targets | `evaluate.py` |
| FL system design and operation | `fl/DESIGN.md`, `fl/RUNBOOK.md`, `CODEBASE.md`, `report/system/main.pdf` |
| What happened during the run (joins, faults, fixes) | `STATUS.md` log, entries 2026-12-02 to 2026-12-05 |

Facts worth a line in the paper, each with its source:
- Server: a cloud CPU machine. Sites pull tasks over HTTPS (`REAL_RUN/README.md`, "Server").
- Imperial ran as one batch job with 2 GPUs and 5 workers, direct HTTPS, joined 2026-12-04 00:34 (`STATUS.md` log).
- Faults: empty HTTP 404s from the cloud proxy (fixed by retrying, 2026-12-03), one site's GPU out of memory
  because another process held it (42 runs failed and were revived, 2026-12-04).
- Convergence limits: `summary_real1.md` line 512. 7 of 40 shared runs peaked at round 50.
- All 15 ABC4D finetunes kept the start model (line 539).

The old paper's Methods (`paper/npj/main.tex`, lines 308 to 700) describe the same cohorts and system in more words.
Its protocol and numbers are OLD. Reuse wording for dataset descriptions only, and check each fact against the files
above.

## 6. Introduction: agreed flow (author, 2026-12-09)

1. What T1D is. How people manage it with CGM.
2. Deep learning forecasting from CGM. More data gives better models.
3. Data sit in silos. A site with little data cannot train a good model.
4. FL as a solution. Related work. Our questions: does FL help the sites that take part? Does it help new sites?
   How close does it get to centralised training, and what closes the gap?
5. What we did.

Drafted in `sections/introduction.tex` on 2026-12-09 with the additions below (author: 'draft it as u see fit').
Six paragraphs, about 600 words. The author: "the paragraph is fine for now at least", and will edit it. Its
citations: `citation_checks/introduction.md`.

Claude's additions:
- One clause on why forecasts matter: alerts before lows and highs, and automated insulin delivery.
- Sites differ (age, therapy, sensor). This is why a model from one site may not fit another, and why FedAvg falls
  short of centralised training. Questions 2 and 4 need this set up.
- State the gap in earlier FL work on glucose in one sentence, after the related work.
- One sentence that introduces distillation and its need for unlabelled public data.
- End paragraph 5 with the main findings, as Nature-style papers do. The 7-day context gets one clause there.
- Keep paragraph 3 to two separate points: small data overfits (ARISES), and populations differ. Do not say local
  models are always poor: in the results, large sites' own models win at 120 min on new sites.

## 7. References

`paper/fl_cgm/references.bib` is a copy of the old paper's file (65 entries, checked in 2026-09) plus 9 entries
added on 2026-12-09 from Crossref. Keys below marked "in bib" are there. "Checked" means the DOI resolves in
Crossref with this title, journal and year (2026-12-09). It does NOT mean the paper was read. For the Introduction's
30 references the detail is in `citation_checks/introduction.md`, which supersedes this table for them.

| Claim | Reference | State |
|---|---|---|
| T1D numbers: about 8.4 million people in 2021 | `gregory2022t1dindex` | in bib. Number from the abstract |
| Glucose targets, time in range | `battelino2019tir` | in bib |
| CGM improves control | `beck2017diamond` (JAMA 2017) | in bib, abstract read |
| Forecasts for alerts and insulin automation | `vettoretti2020advanced`, `bekiari2018ap` | in bib |
| Predictive suspend cuts lows | `forlenza2018prolog` (Diabetes Care 2018) | in bib, abstract read |
| Deep learning forecasters | `martinsson2020`, `sergazinov2023gluformer`, `zhu2024gpformer`, `jaloli2023cnnlstm` | in bib |
|  | `li2020glunet` (IEEE JBHI 2020) | in bib, title only |
| Public datasets are few and small | `marling2020ohio`, `sergazinov2024glucobench`, `wolff2026metabonet` | in bib |
| Large pooled CGM data gives models that transfer | `luo2025cgmlsm` (npj Health Systems 2025) | in bib, abstract read: pretrained on 1.6 million CGM records, good zero-shot forecasts on held-out groups |
|  | Lutsker et al., Nature 2026;650:978-986, 10.1038/s41586-025-09925-9 | checked, not in bib. Trained mostly on people without diabetes. Its gains are for health outcomes, not forecasts |
| Borrowing data helps a person with little data | `deng2021transfer` (npj Digit Med 2021, type 2) | in bib, abstract read |
|  | `debois2021transfer` (Comput Methods Programs Biomed 2021) | in bib, abstract read |
| Models lose accuracy on other datasets | `ghimire2024generalize`, `zhu2024gpformer` | in bib |
| Health data stay at the sites | `rieke2020future`, `kaissis2020secure` | in bib |
| FL | `mcmahan2017fedavg` | in bib |
| FL between real hospitals (imaging, records) | `sheller2020federated` | in bib |
|  | `dayan2021exam` (Nat Med 2021, 20 institutes) | in bib, abstract read |
|  | `pati2022fets` (Nat Commun 2022, 71 sites) | in bib, abstract read |
| Most FL studies in health are proof of concept (5.2 % real-life, 612 studies) | `teo2024federated` | in bib. Figures from the abstract. An erratum exists (10.1016/j.xcrm.2024.101481): check it does not change them |
| FL for glucose | `sun2025multicontinental`, `piao2026gluadfl`, `piao2023graph`, `darpit2025fedglu`, `defalco2023federated` | in bib. Sun et al. read: 30 simulated subjects (UVA/Padova), machines in five cities on three continents. The others: abstracts only. "Each person a client, federation simulated" comes from the old paper's reference check |
| Site differences hurt FedAvg | `li2020fedprox`, `karimireddy2020scaffold` | in bib |
| FedDF | `lin2020feddf` (NeurIPS 2020, vol. 33, arXiv:2006.07242) | in bib, checked on the NeurIPS site |
| WISDM | Pratley et al., JAMA 2020;323(23):2397, 10.1001/jama.2020.6928 | checked, not in bib |
| CITY | Laffel et al., JAMA 2020;323(23):2388, 10.1001/jama.2020.6940 | checked, not in bib |
| RT-CGM | JDRF CGM Study Group, N Engl J Med 2008;359(14):1464-1476, 10.1056/NEJMoa0805017 | checked, not in bib. Confirm it covers all 451 people of the dataset |
| SENCE | SENCE Study Group, Diabetes Care 2021;44(2):464-472, 10.2337/dc20-1060 | checked, not in bib |
| ReplaceBG, Flair, T1D-UOM, ARISES, ABC4D, OhioT1DM, BrisT1D, HUPA-UCM | `aleppo2017replacebg`, `bergenstal2021flair`, `alsuhaymi2025t1duom`, `zhu2022arises`, `abc4d_nct`, `marling2020ohio`, `james2025brist1dpaper`, `hidalgo2024hupaucm` | in bib |
| Other pool sources: CLVer, SHD, ShanghaiT1DM, D1NAMO, CTR3 | | not looked up |

Weak spot: no study was found that varies the number of people and shows forecasting error falling. The closest
are the transfer and large-pretraining papers above. Some work argues the other way (`manchanda2025lstm`, in bib:
personal models with little data can match). Word paragraph 2 to fit this, and let our own results carry the claim.

The Scite connector needs a paid plan (2026-12-09). Checks were done with the Crossref API and web search.
