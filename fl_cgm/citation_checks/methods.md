# Citation checks: Methods

Section file: `sections/methods.tex` (lines as of 2026-12-09). 8 cited sentences in the text and 17 dataset rows in
Table `tab:met-data` (body `generated/tab_met_data.tex`, written by `make_numbers.py`). 24 references.
Checked by Claude on 2026-12-09. Metadata: Crossref API (arXiv API where said). Abstracts: PubMed or arXiv unless a
line says otherwise. No paper was read in full. Format and rules: `README.md` in this folder.

**Start with these.** They are the weakest:
- No. 3: ABC4D is cited by its trial registry entry, not by a paper. The author says Imperial has published on
  ABC4D. That paper is not in the bib and was not looked up.
- Row CTR3 of the table: the paper was matched by the study group's name, 30 people and ages 18 to 66. MetaboNet's
  own description of CTR3 was not opened.
- Rows OhioT1DM and D1NAMO: neither paper was opened.
- Population labels "UK, adults" (T1D-UOM, ARISES, ABC4D): only "adults" for ARISES is in a source seen.
- No. 6: Adam is cited as an arXiv preprint. The conference version (ICLR 2015) was not confirmed.
- People counts in the table are from our builds. Several differ from the papers (listed per row). The table does
  not say so.

---

## Cohorts

### 1. L25-27  "ReplaceBG, WISDM, CITY, RT-CGM, SENCE and Flair are datasets from clinical trials."

**[aleppo2017replacebg]** Aleppo et al., Diabetes Care 2017. https://doi.org/10.2337/dc16-2482
- Carries: ReplaceBG is a clinical trial. Table label "adults, pump".
- Evidence (abstract): "A randomized noninferiority clinical trial"; participants "were ≥18 years of age ... used an insulin pump".
- Fit: good. The trial randomised 226 people. Our build has 208 (the MetaboNet release).
- [ ] checked by the author

**[pratley2020wisdm]** Pratley et al., JAMA 2020 (WISDM). https://doi.org/10.1001/jama.2020.6928
- Carries: WISDM is a clinical trial. Table label "adults 60 and over".
- Evidence (abstract): "Randomized clinical trial ... among 203 adults at least 60 years of age with type 1 diabetes".
- Fit: good. 203 randomised, 206 in the public data package and in our build. "53% insulin pump use" in the abstract.
- [ ] checked by the author

**[laffel2020city]** Laffel et al., JAMA 2020 (CITY). https://doi.org/10.1001/jama.2020.6940
- Carries: CITY is a clinical trial. Table label "age 14 to 24".
- Evidence (abstract): "Randomized clinical trial ... including 153 individuals aged 14 to 24 years with type 1 diabetes".
- Fit: good. 153 people, as in our build.
- [ ] checked by the author

**[jdrf2008rtcgm]** JDRF CGM Study Group, N Engl J Med 2008. https://doi.org/10.1056/NEJMoa0805017
- Carries: RT-CGM is a clinical trial (the main cohort).
- Evidence (abstract): "we randomly assigned 322 adults and children who were already receiving intensive therapy for type 1 diabetes"; age groups from "8 to 14 years".
- Fit: good for 322 of the 451 people of the data package.
- [ ] checked by the author

**[jdrf2009rtcgm]** JDRF CGM Study Group, Diabetes Care 2009. https://doi.org/10.2337/dc09-0108
- Carries: the rest of the RT-CGM data package (people with HbA1c under 7.0%).
- Evidence (abstract): "A total of 129 adults and children with intensively treated type 1 diabetes (age range 8-69 years) and A1C <7.0% were randomly assigned".
- Fit: loose. 322 + 129 = 451, the number of people in the data package. That the package is these two cohorts was
  inferred from this sum, not read in the package's documents. The table label "age 8 to 72" comes from our data
  notes (`redo_imperial/REAL_RUN.md`, section 2), not from these abstracts.
- [ ] checked by the author

**[sence2021cgm]** SENCE Study Group, Diabetes Care 2021. https://doi.org/10.2337/dc20-1060
- Carries: SENCE is a clinical trial. Table label "children 2 to 7".
- Evidence (abstract): "6-month, randomized controlled trial including 143 youth 2 to <8 years of age with type 1 diabetes".
- Fit: good. 143 in the abstract, 144 in the data package and our build.
- [ ] checked by the author

**[bergenstal2021flair]** Bergenstal et al., Lancet 2021 (FLAIR). https://doi.org/10.1016/S0140-6736(20)32514-9
- Carries: Flair is a clinical trial. Also L32-33 "Everyone in Flair used automated insulin delivery" and the table label.
- Evidence (abstract): "multinational, randomised, crossover trial ... individuals aged 14-29 years old"; each person used "a MiniMed 670G hybrid closed-loop system" and "the investigational advanced hybrid closed-loop system" in turn.
- Fit: good.
- [ ] checked by the author

### 2. L27  "T1D-UOM was recorded in daily life."

**[alsuhaymi2025t1duom]** Alsuhaymi et al., Scientific Data 2025. https://doi.org/10.1038/s41597-025-05695-1
- Carries: that the data are not from a trial.
- Evidence (abstract): "longitudinal (3-month) real-world data collected from 17 PwT1D participants".
- Fit: good for the sentence. The abstract says 17 people. Our build has 14 (the MetaboNet release). The table label
  "UK, adults" is not in the abstract.
- [ ] checked by the author

### 3. L27-28  "ARISES and ABC4D come from studies at Imperial College London."

**[zhu2022arises]** Zhu et al., npj Digital Medicine 2022. https://doi.org/10.1038/s41746-022-00626-5
- Carries: ARISES is a study. Table label "UK, adults".
- Evidence (abstract): "a six-week longitudinal study in 12 T1D adults using CGM and a clinically validated wearable sensor wristband (NCT ID: NCT03643692)".
- Fit: good for "study", "adults" and 12 people. "Imperial College London" and "UK" are not in the abstract (the
  authors' address was not checked).
- [ ] checked by the author

**[abc4d_nct]** Imperial College London, ClinicalTrials.gov NCT02053051 (registry entry, bib entry from the old paper).
- Carries: ABC4D is a study at Imperial.
- Evidence (earlier check): the bib entry names Imperial College London as the sponsor. The registry page was not opened today.
- Fit: check. A registry entry is a weak reference for a dataset. Replace it with the ABC4D paper if there is one.
  The table label "UK, adults" has no source seen.
- [ ] checked by the author

### 4. L28-30  "We took ReplaceBG, Flair and T1D-UOM from the MetaboNet collection, and WISDM, CITY, RT-CGM and SENCE from the data packages of the trials."

**[wolff2026metabonet]** Wolff et al., J Diabetes Sci Technol 2026 (MetaboNet). https://doi.org/10.1177/19322968261441637 (read at https://arxiv.org/abs/2601.11505)
- Carries: MetaboNet is a collection of public type 1 diabetes datasets.
- Evidence (arXiv abstract): "Multiple publicly available T1D datasets were consolidated into a unified resource, termed the MetaboNet dataset."
- Fit: good. Which datasets it holds is not in the abstract. That our three cohorts come from it is from our code
  (`redo_imperial/data/build_cohorts.py`, `COHORTS`).
- [ ] checked by the author

## Forecasting model

### 5. L94-95  "The model is a transformer with an encoder and a decoder, after GPFormer."

**[vaswani2017attention]** Vaswani et al., NeurIPS 2017. https://arxiv.org/abs/1706.03762
- Carries: what a transformer is.
- Evidence (arXiv abstract): "We propose a new simple network architecture, the Transformer, based solely on attention mechanisms".
- Fit: good.
- [ ] checked by the author

**[zhu2024gpformer]** Zhu et al., IEEE J Biomed Health Inform 2025 (GPFormer). https://doi.org/10.1109/JBHI.2024.3428921
- Carries: our model follows GPFormer.
- Evidence (abstract, as in `introduction.md` No. 5): "GPFormer, a Transformer-based zero-shot learning method designed for multi-horizon glucose prediction".
- Fit: loose. The abstract does not describe the layers. Our model code says it was adapted from the GPFormer code
  (`gpformer_model.py`, first lines). Our settings differ from the paper's (loss, history tokens, change target).
- [ ] checked by the author

## Training

### 6. L112  "All models were trained with Adam at a learning rate of 10^-4, without weight decay, in batches of 240 windows."

**[kingma2014adam]** Kingma and Ba, arXiv:1412.6980, 2014. https://arxiv.org/abs/1412.6980
- Carries: what Adam is.
- Evidence (arXiv abstract): "We introduce Adam, an algorithm for first-order gradient-based optimization of stochastic objective functions".
- Fit: good. Cited as the arXiv preprint. Many papers cite it as ICLR 2015, which was not confirmed here.
- [ ] checked by the author

### 7. L125  "FedAvg." (the heading of the paragraph that describes the method)

**[mcmahan2017fedavg]** McMahan et al., AISTATS 2017. https://arxiv.org/abs/1602.05629
- Carries: the method.
- Evidence (abstract, as in `introduction.md` No. 13): "learns a shared model by aggregating locally-computed updates".
- Fit: good for the idea. Our variant differs: Adam at the clients with its state kept, and steps per client set by
  data size. These are described in the text and come from our code.
- [ ] checked by the author

### 8. L131  "FedDF." (the heading of the paragraph that describes the method)

**[lin2020feddf]** Lin et al., NeurIPS 2020 (FedDF). https://arxiv.org/abs/2006.07242
- Carries: the method.
- Evidence (abstract, as in `introduction.md` No. 18): "training the central classifier through unlabeled data on the outputs of the models from the clients".
- Fit: good for the idea. The paper is about classification. Ours is a regression form: the target is the weighted
  mean forecast, with a squared-error loss (`fl/tasks.py`, `distill`). The paper was not read for its settings.
- [ ] checked by the author

## Table `tab:met-data`, pool rows (the "Ref." and "Population" columns)

### 9. Row CLVer  "age 7 to 17, new diagnosis, standard care"

**[mcvean2023clver]** McVean et al., JAMA 2023 (CLVer). https://doi.org/10.1001/jama.2023.2063
- Carries: the source and the label.
- Evidence (abstract): "youths with newly diagnosed type 1 diabetes aged 7 to 17 years"; "standard care, which included use of a continuous glucose monitor (n = 52)".
- Fit: good. We use only the standard-care arm (`data/make_dfout.py`: roster groups "Usual Care"). 52 in the paper, 51 with windows in the pool.
- [ ] checked by the author

### 10. Row CTR3  "adults, automated insulin delivery"

**[anderson2016ctr3]** Anderson et al., Diabetes Care 2016. https://doi.org/10.2337/dc15-2468
- Carries: the source and the label.
- Evidence (abstract): "30 participants 18-66 years old with type 1 diabetes"; "2 weeks of overnight-only CLC and 2 weeks of 24/7 CLC at home"; group name "Control to Range Study Group" (PubMed).
- Fit: check. Our notes list CTR3 with 30 people aged 18 to 66 (`redo_imperial/README.md`, line 325), which matches.
  MetaboNet's own description of CTR3 was not opened. The pool uses 25 of the 30 people.
- [ ] checked by the author

### 11. Row BrisT1D  "UK, young adults"

**[james2025brist1dpaper]** James et al., arXiv:2507.17757, 2025. https://arxiv.org/abs/2507.17757
- Carries: the source and the label.
- Evidence (arXiv abstract): "a longitudinal study of 24 young adults in the UK who used a smartwatch alongside their usual T1D management".
- Fit: good. 24 in the paper, 18 in the pool (the MetaboNet release, and one person on automated delivery left out).
- [ ] checked by the author

### 12. Row SHD  "adults 60 and over"

**[weinstock2016shd]** Weinstock et al., Diabetes Care 2016. https://doi.org/10.2337/dc15-1426
- Carries: the source and the label.
- Evidence (abstract): "Participants were ≥60 years old with type 1 diabetes for ≥20 years. Case subjects (n = 101) ... Control subjects (n = 100)"; "blinded continuous glucose monitoring (CGM) metrics".
- Fit: good. 201 in the paper, 200 in the pool. That the Jaeb "SHD" package is this study was matched by its name
  (Severe Hypoglycemia in Older Adults) and size, not read in the package.
- [ ] checked by the author

### 13. Row HUPA-UCM  "FreeStyle Libre 2 users"

**[hidalgo2024hupaucm]** Hidalgo et al., Data in Brief 2024. https://doi.org/10.1016/j.dib.2024.110559
- Carries: the source and the label.
- Evidence (abstract): "acquired from 25 people with type 1 diabetes mellitus (T1DM). CGM data was acquired by FreeStyle Libre 2 CGMs".
- Fit: good. 25 in the paper, 22 in the pool (the MetaboNet release).
- [ ] checked by the author

### 14. Row OhioT1DM  (no label)

**[marling2020ohio]** Marling and Bunescu, KDH workshop 2020. https://ceur-ws.org/Vol-2675/paper11.pdf
- Carries: the source.
- Evidence (second-hand, as in `introduction.md` No. 11): the GPFormer abstract calls it "a publicly available dataset including 12 T1D participants". The Marling paper was not opened.
- Fit: check. The pool has 12 people. "Data use agreement" in the Access column is the author's statement
  (2026-12-09). The MetaboNet abstract speaks of a "Data Use Agreement (DUA)-restricted subset" but does not name
  OhioT1DM.
- [ ] checked by the author

### 15. Row ShanghaiT1DM  "China"

**[zhao2023shanghai]** Zhao et al., Scientific Data 2023. https://doi.org/10.1038/s41597-023-01940-7
- Carries: the source and the label.
- Evidence (abstract): "acquired on Type 1 (n = 12) and Type 2 (n = 100) diabetic patients in Shanghai, China".
- Fit: good. 12 people with type 1 diabetes, as in the pool.
- [ ] checked by the author

### 16. Row D1NAMO  (no label)

**[dubosson2018d1namo]** Dubosson et al., Informatics in Medicine Unlocked 2018. https://doi.org/10.1016/j.imu.2018.09.003
- Carries: the source.
- Evidence (title only): "The open D1NAMO dataset: A multi-modal dataset for research on non-invasive type 1 diabetes management". Crossref has no abstract for it.
- Fit: check. The pool has 9 people from it. Nothing else was confirmed.
- [ ] checked by the author

## Claims without a citation

- L34-35 "RT-CGM holds readings from a sensor that records every ten minutes." The sensor is the FreeStyle
  Navigator (`data/build_diadata.py`, `DROP_DEVICE`). No source for its ten-minute interval is cited.
- L36-37 "people wore a sensor that records every 15 minutes." We infer this from the data (over half of a person's
  grid points are filled, `data/make_rotations.py`). No device paper is cited.
- L30, L41 and the Access column: "ARISES and ABC4D are proprietary", "OhioT1DM is released under a data use
  agreement", "the other ... are public". The author's statement (2026-12-09). The licence of each public dataset
  was not checked here.
- L44-46 the ethics approval (Project ID 1665). Copied from the old paper. Marked TODO in the text.
- L71 "A value off that grid is not a sensor reading." Our own reasoning (`data/build_cohorts.py`, step 4).

## Claims from our own results or code

- Every setting printed by a `\V{met/...}` macro: `make_numbers.py`, `methods_block`. It reads
  `redo_imperial/campaigns/real1/campaign.json` and `campaigns/realft/campaign.json` and fails if a setting is not
  the same in every run it is quoted for. It also checks that the public Local models, trained in other campaigns
  (expLC, real_local, expArch, expArch2, real_local6h), used the same step budget, rounds, patience, learning rate,
  batch size and model options.
- L33-34 the 4 and 9 people in WISDM and CITY: `data/cohorts/<cohort>/build_stats.json`, `aid_patients`.
- L35-36 "355 of 451 people": `data/cohorts/RT-CGM/build_stats.json` (`patients_in_source` plus the 96 people left
  with no reading).
- L67-72 preprocessing: `redo_imperial/data/build_cohorts.py` (module docstring, steps 1 to 4).
- L74-79 windows and causal inputs: `data/make_h120.py`, `data_utils_gpformer.py` (`causal_context`).
- L81-85 rotations: `data/make_rotations.py`.
- L87-90 standardisation: `fl/common.py` (`cohort_sums`), run field `norm_from` in the campaign file.
- L94-108 the model: `gpformer_model.py`, `history_gpformer.py` (docstring).
- L114-115 "drew the batches of a cohort in the same order": `fl/common.py` (`Stream`), `fl/tasks.py` (`_set_streams`,
  `central_step`: the stream key is the cohort name in both).
- L117-121 rounds, validation, stopping: `fl/state.py` (`_advance_fl`, `_advance_central`, `_sel_score`, `early_stop`).
- L131-136 FedDF: `fl/tasks.py` (`distill`), `fl/state.py` (`_finish_distill`).
- L138-140 "Each cohort therefore got the same number of steps as in FedAvg": `fl/tasks.py` (`pooled_counts`). Checked
  on seed 42 in the stored results of the run (CL: 845 / 678 / 445 / 24 / 8 steps, equal to FedAvg's split).
- L145-150 finetuning: `fl/tasks.py` (`finetune`).
- L196-209 the system: `redo_imperial/fl/DESIGN.md`, `REAL_RUN/README.md`. GPUs: `results_runs_fl_real1/tasks.csv`,
  column `gpu`.
- L210-211 "The same task gives the same weights on the same type of GPU, and slightly different weights on another
  type": `fl/DESIGN.md`, "Determinism" (measured in the test campaign test1, not in the real run).
- L215-229 scoring and statistics: `evaluate.py`, `investigation/fedvar_rot_analysis.py` (`compare`),
  `investigation/real1_analysis.py` (`check`: same people and window counts in both arms of every difference).
