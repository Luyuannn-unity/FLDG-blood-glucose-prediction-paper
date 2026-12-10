# Citation checks: Discussion

For `sections/discussion.tex`, draft of 2026-12-09. Format and rules: `README.md` in this folder.

All five references below were already checked for the Introduction (`introduction.md`). Nothing was read again
today. Each entry copies the earlier quote and says so. The fit grade is for the Discussion sentence, which is not
the same sentence as in the Introduction.

**2026-12-10:** the whole Discussion was rewritten with the author, paragraph by paragraph (findings first, no
intervals in the text, no limits inside the findings). Only paragraph 6 (limits) keeps the text of 2026-12-09,
with the new terms. All line numbers below are those of `sections/discussion.tex` as committed on 2026-12-10.
No reference was read again today. No new reference was added. Paragraphs 1, 5, 6 and 7 cite nothing.

## Paragraph 2 (finding 1: FL against training alone)

### 1. L40-42  "Sun et al. found that a federated model beat models trained on local data in a study with simulated subjects. Our results agree for clinical data, and they add that the benefit depends on the size of the site."

**[sun2025multicontinental]** Sun et al., IEEE Global Blockchain Conference 2025. https://doi.org/10.1109/GBC60041.2025.11134459 (read at https://arxiv.org/abs/2410.17933 v3)
- Carries: the federated model beat local models. The subjects were simulated.
- Evidence (earlier check, abstract): "Its prediction accuracy consistently outperforms models trained on limited personal data and achieves comparable or even slightly better results than centralized training in certain scenarios".
- Evidence (earlier check, full text): "in-silico data from 30 adult T1D subjects, generated using the UVA/Padova T1D simulator".
- Fit: good. Note: Sun et al. also say their federated model was level with centralised training in some cases. Our paragraph 4 reports that plain FedAvg fell short of CL and that FedDF was level with it. The Discussion does not set these side by side. The author may want one sentence on it.
- [ ] checked by the author

## Paragraph 3 (finding 2: what a federated model means for a new site)

### 2. L62-63  "A large pretrained CGM model has also been shown to forecast well for groups it had not seen."

**[luo2025cgmlsm]** Luo et al., npj Health Systems 2025 (CGM-LSM). https://doi.org/10.1038/s44401-025-00039-y
- Carries: a large pretrained CGM model forecasts well on unseen groups.
- Evidence (earlier check, abstract): "pretrained on 1.6 million CGM records ... consistent zero-shot prediction performance across held-out patient groups".
- Fit: good. The sentence is now in the singular, for one model and one source.
- [ ] checked by the author

## Paragraph 4 (finding 3: how FL approaches centralised training)

### 3. L72-73  "This was expected. When sites differ, the site models drift apart during a round, and averaging them works less well."

**[li2020fedprox]** Li et al., MLSys 2020 (FedProx). https://arxiv.org/abs/1812.06127
- Carries: FedAvg does worse when clients differ.
- Evidence (earlier check, abstract): "in highly heterogeneous settings, FedProx demonstrates significantly more stable and accurate convergence behavior relative to FedAvg".
- Fit: good for "works less well". It does not use the word drift.
- [ ] checked by the author

**[karimireddy2020scaffold]** Karimireddy et al., ICML 2020 (SCAFFOLD). https://arxiv.org/abs/1910.06378
- Carries: the site models drift apart when sites differ.
- Evidence (earlier check, abstract): FedAvg "suffers from 'client-drift' when the data is heterogeneous (non-iid), resulting in unstable and slow convergence".
- Fit: good for drift. It speaks of unstable and slow convergence, not of a worse final model. "During a round" is our wording. "This was expected" is ours: neither paper compares FedAvg with centralised training on CGM data.
- [ ] checked by the author

### 4. L74-75  "In FedDF, the averaged model is trained after each round on public data to match the mean forecast of the site models."

**[lin2020feddf]** Lin et al., NeurIPS 2020 (FedDF). https://arxiv.org/abs/2006.07242
- Carries: what the distillation step does.
- Evidence (earlier check, abstract): "we propose ensemble distillation for model fusion, i.e. training the central classifier through unlabeled data on the outputs of the models from the clients".
- Fit: good for the method. The sentence describes our own step (Methods, FedDF: the target is the weighted mean forecast of the five client models). Lin et al. test classification, not forecasting, and say "unlabeled", not "public".
- [ ] checked by the author

---

## Claims without a citation

| Line | Sentence | Note |
|---|---|---|
| L33-34 | "A cohort of a dozen people is too small to train such a model alone." | Our own result (below), for this model design. Worded as a general fact. |
| L38-40 | "For a clinic, joining a federation instead of training alone therefore gives better forecasts for its own patients, and a model that generalises better to patients from other sites." | Our reading of our own results (below). The second half rests on the single-site local models scored at the four new sites, not on a clinic that used its model elsewhere. |
| L55-56 | "The finetuned model and the local model saw the same data and had the same training budget, so the gain comes from the starting point." | Budget from Methods and Results (finetuning: up to 50 epochs of 500 steps, "the budget of a local model"). The two also differ in normalisation statistics (the start model's), not said in the text. |
| L58-59 | "SENCE is a cohort of children aged two to seven, and the three large client cohorts held people aged 14 and over." | Ages from `redo_imperial/REAL_RUN.md` section 2 (earlier check, not read again): SENCE 2 to 7, ReplaceBG 19 to 78, WISDM 60 and over, CITY 14 to 24. T1D-UOM and ARISES are not checked, so the sentence names the three large cohorts only. No source cited in the text: the cohort papers are cited in Methods. |
| L61-62 | "This suggests that a new site can gain from a federation that holds no people like its own, if it has data to finetune on." | Our reading. It rests on one site (SENCE). |
| L63-64 | "FL offers a way to train such a model on data that cannot be brought together." | Our reading. |
| L69 | "Centralised training sees all the data in one place, so we treat it as the upper bound for FL." | Our framing (author). Worded as "treat", because FedDF was slightly below CL at some sites. |
| L78-82 | "The public data themselves were not the reason. ... So distillation gave a better way to merge the site models, not more data." | Our reading of two numbers (below). Not tested directly in this run. |
| L83-84 | "This suits glucose forecasting, because public CGM datasets exist." | Our own pool: 8 public sources (Methods, `tab:met-data`). |
| L86-87 | "Where public data of the same kind exist, a federation therefore need not trade accuracy for keeping its data at the sites." | Our reading. Accuracy here is RMSE only. |
| L93-94 | "So a design choice made for a single-site model, such as a short context, may not suit a federated model." | No source for "a short context is the usual choice". Bosoni et al. (IEEE BIBM 2024) used 2 h and GlucoFM-Bench 12 h, both read on 2026-12-09, neither cited. |
| L94-95 | "A longer history is worth trying for anyone who builds a federated forecasting model." | Our reading. The same advice closes the context subsection of Results. |
| L98-99 | "Most cohorts come from clinical trials, with selected participants and supervised use of the devices, and routine clinic data may be less clean." | No source. The trial papers of the cohorts are cited in Methods. |
| L107-109 | "Model weights can carry information about the training data, and a clinical deployment should add such protection." | Needs a source. `rieke2020future` and `kaissis2020secure` are in the bib and likely fit. Could not be opened on 2026-12-09 (the publisher's page asked for a login), so not cited. |

## Claims from our own results

File: `redo_imperial/results_runs_fl_real1/summary_real1.md` unless said. All numbers in the text are macros. "Keys"
are keys of `generated/numbers.tex`, read on 2026-12-10. Negative means the first model is better.

| Line | Claim | Where |
|---|---|---|
| L26-28 | FedAvg and FedDF below the local model at every client site at 30 and 60 min, in all five rotations. At 120 min FedAvg ties at CITY | Keys `d/client_vs_local/<h>/FedAvgvsLocal/<site>` and `.../FedDFvsLocal/<site>`: all 5/5 with the interval below zero, except FedAvg at CITY at 120 min (-0.02 [-0.16, +0.12], 4/5) |
| L28-31 | Gain at the three large client sites with FedAvg and FedDF, local-model errors | lines 110-119, 26 (0.17 and 0.56. Local 18.57 at WISDM to 23.55 at CITY) |
| L31-33 | FedDF gain at T1D-UOM and ARISES | line 61 (2.00 and 4.20) |
| L33-34 | A dozen people are too few to train this model alone | lines 524, 530 (Local best round 1 to 6, then worse) |
| L34-35 | Both federated models below every single client-site local model at the four new sites, at every horizon | Keys `single/FedAvg/sigbest` and `single/FedDF/sigbest`: 12 of 12 cases each with the interval below zero (4 sites x 3 horizons), against the best of the five chosen on test |
| L35-37 | Federated minus the best single-site model at the three large new sites, 30 min | Keys `d/single/30/FedAvgvsbest/pubmean` (0.23) and `d/single/30/FedDFvsbest/pubmean` (0.59) |
| L37-38 | The local models of the two small sites transferred worst | Keys `d/single/30/Local<cohort>vsLocal/pubmean`: T1D-UOM +3.00 and ARISES +3.26 against +0.36 to +0.40 for the three large cohorts |
| L47-50 | ABC4D (25 people): zero-shot FedDF below its local model at 30 min and two hours | Keys `d/new_vs_local/30/FedDFvsLocal/ABC4D` (-1.43) and `.../120/...` (-1.99), both 5/5 |
| L50-52 | Large new sites, zero-shot: FedDF beats the local model at 30 min, FedAvg ties, neither beats it at two hours | Keys `d/new_vs_local_pub/30/FedDFvsLocal/mean` (-0.30), `.../30/FedAvgvsLocal/mean` (+0.05), `.../120/FedAvgvsLocal/mean` (+0.43), `.../120/FedDFvsLocal/mean` (+0.16). Per site at 30 min FedAvg is -0.01 (Flair), +0.16 (RT-CGM, interval above zero) and +0.01 (SENCE): "tied" is for the mean, as in Results |
| L52-55 | After finetuning both federated models beat the local model at all three sites and every horizon. Sizes at 30 min and two hours | Keys `ft/new/vsLocal/sig` (36 of 36, all four models), `d/ft/30/FedDFftvsLocal/mean` (-0.70), `d/ft/120/...` (-0.59), `d/ft/30/FedAvgftvsLocal/mean` (-0.38), `d/ft/120/...` (-0.31). Source `redo_imperial/results_runs_fl_realft/summary_realft.md` |
| L56-57 | Finetuning runs stopped after a median of 23 of 50 epochs | Keys `ft/new/epochsmedian` (23), `met/ft/epochs` (50). `summary_realft.md` line 155. The text does not compare this with the rounds of the local models (no macro for them at the new sites) |
| L59-61 | SENCE: FedDF worst zero-shot at two hours, best after finetuning | Keys `d/new_vs_local/120/FedDFvsLocal/<site>`: Flair +0.01, RT-CGM +0.04, SENCE +0.43. Keys `d/ft/120/FedDFftvsLocal/<site>`: Flair -0.55, RT-CGM -0.46, SENCE -0.76 |
| L70 | CL below FedAvg at every client site and new site, all horizons | Keys `cl/FedAvg/behind` (27) of `cl/ncells` (27) |
| L70-72 | FedAvg minus CL at 30 min | Keys `d/client_vs_cl/30/FedAvgvsCL/mean` (+0.29), `d/new_vs_cl/30/FedAvgvsCL/mean` (+0.24) |
| L75-78 | FedDF level with CL | Keys `d/client_vs_cl/<h>/FedDFvsCL/mean`: -0.04, -0.02, +0.02 at 30, 60, 120 min. Keys `d/new_vs_cl/<h>/FedDFvsCL/mean`: -0.07 at each horizon. The text gives the size only ("within") |
| L78-79 | Pool as training data adds little to CL | Key `d/client_vs_cl/30/CLpoolvsCL/mean` (-0.06). New sites -0.08 |
| L79-81 | FedDF close to CL + pool | Keys `d/client_vs_cl/30/FedDFvsCLpool/mean` (+0.02), `.../120/...` (+0.09) |
| L82-83 | After finetuning, FedDF within 0.08 of CL + pool at the large new sites, 30 min | Key `d/ft/30/FedDFftvsCLpoolft/mean` (-0.08, FedDF lower). At 60 and 120 min -0.07 and -0.04 |
| L84 | 8 public sources, 349 people in the pool | Keys `pool/nsources`, `pool/patients` |
| L85 | Distillation "about doubled the compute" | Keys `conv/FedAvgLC/hours` (5.2 to 6.0) and `conv/FedDFLC/hours` (9.8 to 11.8 task-hours) |
| L15-21 | Summary of the four findings | Repeats paragraphs 2 to 5. See their rows in this table |
| L90-92 | Seven days against six hours: every model improved at two hours at the client sites, the federated and centralised models more than the local models | Keys `d/lc_vs_6h/120/<model>/mean`: Local -1.91, FedAvg -2.79, FedDF -2.89, CL -2.90, CL + pool -2.90 (all intervals below zero). Results, Fig. `fig:res-context` |
| L92-93 | Three large client sites, two hours: FedAvg behind the local model with six hours, ahead with seven days | Keys `d/vs_local_6h_big3/120/FedAvg6hvsLocal6h/mean` (+0.38 [+0.11, +0.65]) and `d/client_vs_local_big3/120/FedAvgvsLocal/mean` (-0.19 [-0.26, -0.11]) |
| L101-103 | 7 of the 40 federated and centralised models had their best validation score in the last round | lines 516-523. Keys `conv/shared/at50` (7), `conv/shared/n` (40) |
| L111-113 | Close: a better model than a site could train alone, a model for sites outside to use or finetune, level with centralised training | Repeats paragraphs 2 to 4. "Matched centralised training" is the row "FedDF level with CL" |

## Not used: RMSE published by others on our cohorts

The author decided on 2026-12-09 to leave this comparison out. What was read, in case it comes back:

| Cohort | Paper | Reported | Why not comparable |
|---|---|---|---|
| WISDM | Bosoni et al., IEEE BIBM 2024, 10.1109/BIBM62325.2024.10822179 (full text) | generic model 19.6 at 30 min, 34.9 at 60 min. Split by patient, 142 train and 52 test people, CGM only | Client site here. Their persistence is 26.7 / 41.0, ours 23.48 / 39.07, so the test data differ |
| CITY | Dylag, arXiv:2302.12856 (evaluation section) | LSTM 28.55 at 60 min | A student project report. Split by sequence, not by patient. RMSE averaged over batches |
| RT-CGM | Aliberti et al., IEEE Access 2019, 10.1109/ACCESS.2019.2919184 (dataset and results sections) | LSTM trained on raw data 19.47 / 32.38 at 30 / 60 min. Trained on filtered data 5.93 / 13.21. Split by patient, 316 train and 135 test people | 398,578 samples from 451 people in all, about three days each, chosen as sequences with few gaps. No persistence baseline. The 5.93 has zero time lag and is not credible as a forecast of raw CGM |
| RT-CGM | Arora et al., Sadhana 2025, 10.1007/s12046-024-02657-y (full text) | 30.84 at 60 min, CGM only, same 316 / 135 split and sample counts as Aliberti | Same small subset. No baseline |
| ReplaceBG | GPFormer, `zhu2024gpformer` (from the old paper's table, not read again) | 19.2 / 32.3 | Client site here |
| Flair, SENCE | none found | | |

Ours for reference (`summary_real1.md` lines 26 and 30, 30 / 60 min): RT-CGM FedDF 21.35 / 34.22, Local 21.57 / 34.39,
persistence 25.88 / 41.13. On the face of it the two RT-CGM papers report lower errors than ours.
