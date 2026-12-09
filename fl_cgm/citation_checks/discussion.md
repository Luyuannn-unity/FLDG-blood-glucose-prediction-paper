# Citation checks: Discussion

For `sections/discussion.tex`, draft of 2026-12-09. Format and rules: `README.md` in this folder.

All five references below were already checked for the Introduction (`introduction.md`). Nothing was read again
today. Each entry copies the earlier quote and says so. The fit grade is for the Discussion sentence, which is not
the same sentence as in the Introduction.

## Paragraph 2 (who gains)

### 1. L28-29  "Sun et al. found that a federated model beat models trained on local data in a study with simulated subjects."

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
| L24-25 | "A model trained on a dozen people overfits within a few rounds." | Our own result (below). Worded as a general fact. |
| L25-26 | "... and many clinical cohorts are small." | No source. The Introduction supports it with our own three UK cohorts. |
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
| L20-22 | FedDF gain at the three large client sites, Local errors | lines 110-119, 26 |
| L22 | "This gain held in every test rotation" | line 119, 5/5 |
| L23-24 | Gains at T1D-UOM and ARISES | line 61 |
| L24-25 | Small-cohort Local models overfit early | lines 524, 530 (best round 1 to 6) |
| L27-28 | Shared models beat the borrowed Local model of one large site | lines 302-388 (ARISES and ABC4D, with intervals). At Flair, RT-CGM and SENCE point values only (Results, new sites) |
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
