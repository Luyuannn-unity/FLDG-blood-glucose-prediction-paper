# Citation checks: Discussion

For `sections/discussion.tex`, draft of 2026-12-09. Format and rules: `README.md` in this folder.

All five references below were already checked for the Introduction (`introduction.md`). Nothing was read again
today. Each entry copies the earlier quote and says so. The fit grade is for the Discussion sentence, which is not
the same sentence as in the Introduction.

**2026-12-10:** paragraph 2 was rewritten with the author (finding 1: FL against training alone). Its entries below
have the new line numbers. Paragraphs 3 to 7 are not rewritten yet: their text now sits 8 lines lower than the line
numbers given here. They get new numbers when each is rewritten.

## Paragraph 2 (finding 1: FL against training alone)

### 1. L36-38  "Sun et al. found that a federated model beat models trained on local data in a study with simulated subjects. Our results agree for clinical data, and they add that the benefit depends on the size of the site."

**[sun2025multicontinental]** Sun et al., IEEE Global Blockchain Conference 2025. https://doi.org/10.1109/GBC60041.2025.11134459 (read at https://arxiv.org/abs/2410.17933 v3)
- Carries: the federated model beat local models. The subjects were simulated.
- Evidence (earlier check, abstract): "Its prediction accuracy consistently outperforms models trained on limited personal data and achieves comparable or even slightly better results than centralized training in certain scenarios".
- Evidence (earlier check, full text): "in-silico data from 30 adult T1D subjects, generated using the UVA/Padova T1D simulator".
- Fit: good. Note: Sun et al. also say their federated model was level with centralised training in some cases. Our paragraph 3 reports a gap between FedAvg and CL. The Discussion does not set these side by side yet. The author may want one sentence on it.
- [ ] checked by the author

## Paragraph 3 (averaging against distillation)

### 2. L33-35  "This fits what is known about averaging. When sites differ, the site models drift apart during a round, and averaging them works less well."

**[li2020fedprox]** Li et al., MLSys 2020 (FedProx). https://arxiv.org/abs/1812.06127
- Carries: FedAvg does worse when clients differ.
- Evidence (earlier check, abstract): "in highly heterogeneous settings, FedProx demonstrates significantly more stable and accurate convergence behavior relative to FedAvg".
- Fit: good for "works less well". It does not use the word drift.
- [ ] checked by the author

**[karimireddy2020scaffold]** Karimireddy et al., ICML 2020 (SCAFFOLD). https://arxiv.org/abs/1910.06378
- Carries: the site models drift apart when sites differ.
- Evidence (earlier check, abstract): FedAvg "suffers from 'client-drift' when the data is heterogeneous (non-iid), resulting in unstable and slow convergence".
- Fit: good for drift. It speaks of unstable and slow convergence, not of a worse final model. "During a round" is our wording.
- [ ] checked by the author

### 3. L35-36  "After each round, the averaged model is trained on public data to match the mean forecast of the site models."

**[lin2020feddf]** Lin et al., NeurIPS 2020 (FedDF). https://arxiv.org/abs/2006.07242
- Carries: what the distillation step does.
- Evidence (earlier check, abstract): "we propose ensemble distillation for model fusion, i.e. training the central classifier through unlabeled data on the outputs of the models from the clients".
- Fit: good for the method. The sentence describes our own step (Methods, FedDF: the target is the weighted mean forecast of the five client models). Lin et al. test classification, not forecasting, and say "unlabeled", not "public".
- [ ] checked by the author

## Paragraph 4 (new sites)

### 4. L55-56  "Large pretrained CGM models also forecast well for groups they have not seen."

**[luo2025cgmlsm]** Luo et al., npj Health Systems 2025 (CGM-LSM). https://doi.org/10.1038/s44401-025-00039-y
- Carries: a large pretrained CGM model forecasts well on unseen groups.
- Evidence (earlier check, abstract): "pretrained on 1.6 million CGM records ... consistent zero-shot prediction performance across held-out patient groups".
- Fit: good for one model. The sentence says "models" in the plural with one source. Make it singular, or add a second source.
- [ ] checked by the author

---

## Claims without a citation

| Line | Sentence | Note |
|---|---|---|
| L29-30 | "A cohort of a dozen people is too small to train such a model alone." | Our own result (below), for this model design. Worded as a general fact. |
| L34-36 | "For a clinic, joining a federation instead of training alone therefore gives better forecasts for its own patients, and a model that generalises better to patients from other sites." | Our reading of our own results (below). The second half rests on the single-site Local models scored at the four new sites, not on a clinic that used its model elsewhere. |
| L48-50 | "A likely reason for the pattern is that a short forecast follows the recent trend of the sensor signal, which behaves alike in everyone. A two-hour forecast depends on meals, insulin and daily routine, which differ between populations." | Our reading, not tested. A source on what drives glucose over two hours would help. |
| L47 | "The loss was clearest at SENCE, a cohort of children aged two to seven. No client cohort held children this young." | Ages from `redo_imperial/REAL_RUN.md` section 2: SENCE 2 to 7, ReplaceBG 19 to 78, WISDM 60 and over, CITY 14 to 24. T1D-UOM and ARISES not checked (TODO in the text). |
| L59-62 | The two possible reasons for the context finding. | Our reading, not tested. Said so in the text. |
| L64 | "Design choices made for single-site models, such as a short context, may not suit shared models." | No source for "a short context is the usual choice". Bosoni et al. (IEEE BIBM 2024) used 2 h and GlucoFM-Bench 12 h, both read today, neither cited. |
| L70-71 | "Most cohorts come from clinical trials, with selected participants and supervised use of the devices, and routine clinic data may be less clean." | No source. The trial papers of the cohorts are cited in Methods. |
| L79-80 | "Model weights can carry information about the training data, and a clinical deployment should add such protection." | Needs a source. `rieke2020future` and `kaissis2020secure` are in the bib and likely fit. Could not be opened today (the publisher's page asked for a login), so not cited. |

## Claims from our own results

File: `redo_imperial/results_runs_fl_real1/summary_real1.md` unless said. All numbers in the text are macros.

| Line | Claim | Where |
|---|---|---|
| L15-16 | A site that joined got a better model. Smallest sites gained most | lines 52-79. Exception: FedAvg tied with Local at CITY at 120 min (line 76) |
| L17-18 | Shared models did not beat a large new site's own model at two hours | lines 188-195 |
| L23-24 | FedAvg and FedDF below Local at every client site at 30 and 60 min, in all five rotations. At 120 min FedAvg ties at CITY | Checked 2026-12-10 in `generated/numbers.tex`, keys `d/client_vs_local/<h>/FedAvgvsLocal/<site>` and `.../FedDFvsLocal/<site>`: all 5/5 with the interval below zero, except FedAvg at CITY at 120 min (-0.02 [-0.16, +0.12], 4/5) |
| L25-27 | Gain at the three large client sites with FedAvg and FedDF, Local errors | lines 110-119, 26 (0.17 and 0.56. Local 18.57 at WISDM to 23.55 at CITY) |
| L27-29 | FedDF gain at T1D-UOM and ARISES | line 61 (2.00 and 4.20) |
| L29-30 | A dozen people are too few to train this model alone | lines 524, 530 (Local best round 1 to 6, then worse) |
| L30-31 | Both federated models below every single client-site Local model at the four new sites, at every horizon | Keys `single/FedAvg/sigbest` and `single/FedDF/sigbest`: 12 of 12 cases each with the interval below zero (4 sites x 3 horizons), against the best of the five chosen on test |
| L31-33 | Federated minus the best single-site model at the three large new sites, 30 min | Keys `d/single/30/FedAvgvsbest/pubmean` (0.23) and `d/single/30/FedDFvsbest/pubmean` (0.59) |
| L33-34 | The Local models of the two small sites transferred worst | Keys `d/single/30/Local<cohort>vsLocal/pubmean`: T1D-UOM +3.00 and ARISES +3.26 against +0.36 to +0.40 for the three large cohorts |
| L32-33 | FedAvg short of CL at every client site, widest at CITY | line 203 |
| L37-38 | Pool as training data adds little to CL | line 206 |
| L40 | Distillation "about doubled the compute" | lines 516-517 (5.2 to 6.0 against 9.8 to 11.8 task-hours) |
| L40-41 | No gain over FedAvg at T1D-UOM | lines 207, 217, 227 |
| L43-45 | ABC4D gain at the three horizons | lines 148, 157, 166 |
| L45-46 | Large new sites: little at 30 min, nothing at two hours | lines 172-195 |
| L52-54 | ABC4D finetunes kept the start model | lines 539-557 |
| L58-60 | CITY, FedAvg against Local, 6 h and 7 days, at 120 min | lines 446, 76 |
| L65-66 | Local models of the large cohorts still improving | lines 527-529 (ReplaceBG best round 50 in 4 of 5 rotations) |
| L74-75 | Shared models at their best in the last round | lines 516-523 |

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
