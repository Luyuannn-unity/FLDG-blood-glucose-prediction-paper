# Citation checks: Introduction

Section file: `sections/introduction.tex` (lines as of 2026-12-09). 17 cited sentences, 30 references. Entries are numbered 1 to 19 (No. 9 is a flag, No. 15 has no citation of its own).
Checked by Claude on 2026-12-09: abstracts on PubMed or arXiv unless a line says otherwise. Nothing was read in
full except Sun et al. (the arXiv text). Format and rules: `README.md` in this folder.

**Start with these.** They are the weakest:
- No. 16: "treated each person as a client and simulated the federation". Not confirmed from the sources.
- No. 9: "sensor" has no source. Ghimire does not report a loss of accuracy in its abstract.
- No. 10: "privacy law" and "device makers" are not in the sources seen.
- No. 11: "widely used" has no source. Marling's paper itself was not opened.
- No. 2: the range itself is not in the abstract seen.

---

## Paragraph 1

### 1. L6  "Type 1 diabetes affects about 8.4 million people worldwide."

**[gregory2022t1dindex]** Gregory et al., Lancet Diabetes Endocrinol 2022. https://doi.org/10.1016/S2213-8587(22)00218-2
- Carries: the number.
- Evidence (abstract): "In 2021, there were about 8.4 (95% uncertainty interval 8.1-8.8) million individuals worldwide with type 1 diabetes".
- Fit: good. The figure is a model estimate for 2021. An erratum exists (10.1016/S2213-8587(22)00280-7), not read.
- [ ] checked by the author

### 2. L6-7  "People with the condition take insulin for life and must keep their glucose within a narrow range."

**[battelino2019tir]** Battelino et al., Diabetes Care 2019. https://doi.org/10.2337/dci19-0028
- Carries: that there is an agreed target range for glucose.
- Evidence (abstract): "This article summarizes the ATTD consensus recommendations for relevant aspects of CGM data utilization and reporting among the various diabetes populations."
- Fit: loose. The abstract does not give the range (70 to 180 mg/dL is in the paper body, not seen). "Take insulin for life" is not carried by this citation.
- [ ] checked by the author

### 3. L8-9  "Continuous glucose monitors (CGM) record a reading every five minutes, and their use improves glucose control."

**[beck2017diamond]** Beck et al., JAMA 2017 (DIAMOND trial). https://doi.org/10.1001/jama.2016.19975
- Carries: CGM use improves control.
- Evidence (abstract): "Mean HbA1c reduction from baseline was 1.1% at 12 weeks and 1.0% at 24 weeks in the CGM group and 0.5% and 0.4%, respectively, in the control group".
- Fit: good for one trial in adults on insulin injections (158 people). "Every five minutes" is not carried by this citation. Vettoretti (No. 4) says "every 1-5 min".
- [ ] checked by the author

### 4. L9-11  "A forecast of the next one or two hours adds to this. It can warn of a low or a high before it happens, and it lets an insulin pump act early."

**[vettoretti2020advanced]** Vettoretti et al., Sensors 2020 (review). https://doi.org/10.3390/s20143870
- Carries: forecasts can warn of lows and highs.
- Evidence (abstract): CGM gives "two key pieces of information for improving the determination of exogenous insulin administration and the prediction of forthcoming adverse events, such as hypo-/hyper-glycemia".
- Fit: good.
- [ ] checked by the author

**[forlenza2018prolog]** Forlenza et al., Diabetes Care 2018 (PROLOG trial). https://doi.org/10.2337/dc18-0771
- Carries: a pump that acts on a predicted low reduces lows.
- Evidence (abstract): a system "designed to reduce insulin delivery when trends in continuous glucose monitoring (CGM) glucose concentrations predict future hypoglycemia" gave "a 31% reduction in the time <70 mg/dL".
- Fit: good.
- [ ] checked by the author

**[bekiari2018ap]** Bekiari et al., BMJ 2018 (meta-analysis). https://doi.org/10.1136/bmj.k1310
- Carries: automated insulin delivery helps.
- Evidence (abstract): "Proportion of time in the near normoglycaemic range (3.9-10.0 mmol/L) was significantly higher with artificial pancreas use".
- Fit: loose. It shows that automated delivery helps. It does not say forecasts are the reason. "One or two hours" has no source.
- [ ] checked by the author

## Paragraph 2

### 5. L13-14  "Deep learning models now make such forecasts."

**[martinsson2020]** Martinsson et al., J Healthc Inform Res 2020. https://doi.org/10.1007/s41666-019-00059-y
- Carries: an example of a deep learning forecaster.
- Evidence (abstract): "an approach for predicting blood glucose levels for diabetics up to 1 h into the future. The approach is based on recurrent neural networks".
- Fit: good.
- [ ] checked by the author

**[li2020glunet]** Li et al., IEEE J Biomed Health Inform 2020 (GluNet). https://doi.org/10.1109/JBHI.2019.2931842
- Carries: an example of a deep learning forecaster.
- Evidence (abstract): "a personalized deep neural network to predict the probabilistic distribution of short-term (30-60 minutes) future CGM measurements".
- Fit: good.
- [ ] checked by the author

**[sergazinov2023gluformer]** Sergazinov et al., ICASSP 2023 (Gluformer). https://doi.org/10.1109/ICASSP49357.2023.10096419 (abstract read at https://arxiv.org/abs/2209.04526)
- Carries: an example of a transformer forecaster.
- Evidence (abstract): "we utilize the Transformer architecture. We empirically demonstrate the superiority of our method ... on the synthetic and benchmark glucose data sets."
- Fit: good.
- [ ] checked by the author

**[zhu2024gpformer]** Zhu et al., IEEE J Biomed Health Inform 2025 (GPFormer). https://doi.org/10.1109/JBHI.2024.3428921
- Carries: an example of a transformer forecaster, up to two hours.
- Evidence (abstract): "GPFormer, a Transformer-based zero-shot learning method designed for multi-horizon glucose prediction ... up to a prediction horizon of two hours".
- Fit: good.
- [ ] checked by the author

### 6. L15-16  "A model pretrained on 1.6 million CGM records forecast accurately for groups of people it had not seen."

**[luo2025cgmlsm]** Luo et al., npj Health Systems 2025 (CGM-LSM). https://doi.org/10.1038/s44401-025-00039-y
- Carries: large pooled data gives a model that works on unseen groups.
- Evidence (abstract): "pretrained on 1.6 million CGM records ... a 48.51% reduction in root mean square error in 1-h horizon forecasting and consistent zero-shot prediction performance across held-out patient groups".
- Fit: good. Check what a "record" is: the preprint (arXiv:2412.09727) spoke of 15.96 million glucose records from 592 patients.
- [ ] checked by the author

### 7. L16-17  "Data from one person are often too few to train a model, and borrowing data from other people helps."

**[deng2021transfer]** Deng et al., npj Digit Med 2021. https://doi.org/10.1038/s41746-021-00480-x
- Carries: both halves of the sentence.
- Evidence (abstract): "the dataset of each patient is often too small to train a patient-specific deep-learning model ... We tackle these two challenges using transfer learning and data augmentation".
- Fit: good, but the study is in type 2 diabetes.
- [ ] checked by the author

**[debois2021transfer]** De Bois et al., Comput Methods Programs Biomed 2021. https://doi.org/10.1016/j.cmpb.2020.105874
- Carries: borrowing data from other people and datasets helps.
- Evidence (abstract): "transferring knowledge is beneficial in general ... it shines when using data from different datasets, or when there is too little data in an intra-dataset situation".
- Fit: good.
- [ ] checked by the author

### 8. L17-19  "How well a model trained on one population works on another is less certain. Populations differ in age, treatment and sensor."

**[ghimire2024generalize]** Ghimire et al., PLOS ONE 2024. https://doi.org/10.1371/journal.pone.0310801
- Carries: transfer between datasets is an open question, and populations differ.
- Evidence (abstract): "To evaluate the generalization capabilities of each model, four datasets of varying sizes, encompassing samples from different age groups and conditions, are utilized."
- Fit: loose. The paper studies the question. Its abstract does not say that accuracy drops on another dataset.
- [ ] checked by the author

**[zhu2024gpformer]** as in No. 5.
- Carries: forecasting across populations is hard, and populations differ in treatment.
- Evidence (abstract): "developing a prediction algorithm applicable across diverse populations remains a significant challenge"; the datasets span "outpatient and inpatient settings, various intervention strategies, and demographic variability".
- Fit: good for the first sentence, and for age and treatment.
- [ ] checked by the author

**No. 9 (flag).** "Sensor" in this sentence has no source. Either find one or drop the word.

## Paragraph 3

### 10. L21-23  "CGM records are personal health data. Hospitals, trials and device makers hold them, and privacy law limits moving them between institutions."

**[rieke2020future]** Rieke et al., npj Digit Med 2020. https://doi.org/10.1038/s41746-020-00323-1
- Carries: medical data sit in silos and privacy restricts access.
- Evidence (abstract): "Existing medical data is not fully exploited by ML primarily because it sits in data silos and privacy concerns restrict access to this data."
- Fit: good for silos and privacy in general. It is about medical data, not CGM. It says "privacy concerns", not "law". "Device makers" is not in it.
- [ ] checked by the author

**[kaissis2020secure]** Kaissis et al., Nat Mach Intell 2020. https://doi.org/10.1038/s42256-020-0186-1
- Carries: privacy rules limit sharing of medical data.
- Evidence: title only ("Secure, privacy-preserving and federated machine learning in medical imaging"). No abstract was available.
- Fit: check. It is about medical imaging.
- [ ] checked by the author

### 11. L23-24  "Public datasets are few, and a widely used benchmark holds 12 people."

**[marling2020ohio]** Marling and Bunescu, KDH workshop 2020 (OhioT1DM). https://ceur-ws.org/Vol-2675/paper11.pdf
- Carries: the benchmark holds 12 people.
- Evidence (second-hand, GPFormer abstract): "the OhioT1DM dataset, a publicly available dataset including 12 T1D participants". The Marling paper itself was not opened.
- Fit: check. "Widely used" has no source.
- [ ] checked by the author

**[sergazinov2024glucobench]** Sergazinov et al., ICLR 2024 (GlucoBench). https://openreview.net/forum?id=cUSNs8nGaV (abstract read at https://arxiv.org/abs/2410.05780)
- Carries: public CGM datasets are few.
- Evidence (abstract): "these methods are typically evaluated on small, private datasets, impeding reproducibility".
- Fit: loose. It says evaluations use small private datasets. It does not say public datasets are few.
- [ ] checked by the author

## Paragraph 4

### 12. L28-29  "Federated learning (FL) offers a way out. Each site trains the model on its own data, and only model weights leave the site."

**[mcmahan2017fedavg]** McMahan et al., AISTATS 2017. https://arxiv.org/abs/1602.05629
- Carries: what FL is.
- Evidence (abstract): "leaves the training data distributed on the mobile devices, and learns a shared model by aggregating locally-computed updates. We term this decentralized approach Federated Learning."
- Fit: good.
- [ ] checked by the author

### 13. L29-30  "FL has trained clinical models across tens of hospitals."

**[dayan2021exam]** Dayan et al., Nat Med 2021. https://doi.org/10.1038/s41591-021-01506-3
- Carries: a real FL study across many hospitals.
- Evidence (abstract): "we used data from 20 institutes across the globe to train a FL model, called EXAM".
- Fit: good.
- [ ] checked by the author

**[pati2022fets]** Pati et al., Nat Commun 2022. https://doi.org/10.1038/s41467-022-33407-5
- Carries: a real FL study across many hospitals.
- Evidence (abstract): "the largest FL study to-date, involving data from 71 sites across 6 continents".
- Fit: good.
- [ ] checked by the author

### 14. L30-31  "Such deployments are still rare. In a review of 612 FL studies in health, only 5.2% applied FL in real life."

**[teo2024federated]** Teo et al., Cell Rep Med 2024. https://doi.org/10.1016/j.xcrm.2024.101419
- Carries: both numbers.
- Evidence (abstract): "612 articles are included in the final analysis. The majority of articles are proof-of-concepts studies, and only 5.2% are studies with real-life application of FL."
- Fit: good. An erratum exists (10.1016/j.xcrm.2024.101481), not read. Check it does not change the numbers.
- [ ] checked by the author

### 15. L31  "Glucose forecasting follows this pattern."

No citation of its own. It rests on No. 16.

### 16. L31-33  "Earlier federated work treated each person as a client and simulated the federation."

The sentence comes from the old paper's reference check (`paper/npj/main.tex` lines 250 to 253), not from a fresh
reading. Two claims must hold for each paper: each person is a client, and the federation was simulated.

**[piao2023graph]** Piao and Li, arXiv 2023. https://arxiv.org/abs/2312.12541
- Evidence (abstract): "we employed federated learning (FL) ... Our method was validated using the OhioT1DM'18 and OhioT1DM'20".
- Fit: check. Neither claim is in the part of the abstract seen.
- [ ] checked by the author

**[piao2026gluadfl]** Piao et al., IEEE J Biomed Health Inform 2026 (GluADFL). https://doi.org/10.1109/JBHI.2025.3573954
- Evidence (abstract): "such data is often stored on personal devices ... four distinct T1D datasets, comprising 298 participants ... By adjusting the ratios of inactive participants".
- Fit: "each person a client" fits. "Simulated" is not stated in the abstract.
- [ ] checked by the author

**[darpit2025fedglu]** Darpit et al., Sci Rep 2025 (FedGlu). https://doi.org/10.1038/s41598-025-22316-4
- Evidence (abstract): "training models locally and sharing only model parameters across other patients ... across 125 patients".
- Fit: "each person a client" fits. "Simulated" is not stated in the abstract. An erratum exists (10.1038/s41598-026-36109-w), not read.
- [ ] checked by the author

**[defalco2023federated]** De Falco et al., Sensors 2023. https://doi.org/10.3390/s23062957
- Evidence (abstract): "a master/slave approach in which each slave contains local data".
- Fit: check. The abstract does not say that a slave is one person, or that the set-up was simulated.
- [ ] checked by the author

### 17. L33-35  "Sun et al. went further and ran a federated glucose model on machines in five cities across three continents. It beat models trained on local data alone, in a study with simulated subjects."

**[sun2025multicontinental]** Sun et al., IEEE Global Blockchain Conference 2025. https://doi.org/10.1109/GBC60041.2025.11134459 (read at https://arxiv.org/abs/2410.17933 v3)
- Carries: all three parts.
- Evidence (full text): "deployed and tested in a decentralized manner on four PCs and one server located in five cities across three continents"; "in-silico data from 30 adult T1D subjects, generated using the UVA/Padova T1D simulator".
- Evidence (abstract): "Its prediction accuracy consistently outperforms models trained on limited personal data and achieves comparable or even slightly better results than centralized training in certain scenarios".
- Fit: good. The arXiv text was read, not the IEEE version. Sun et al. also compared with centralised training. The Introduction does not say so yet.
- [ ] checked by the author

## Paragraph 5

### 18. L40-42  "Sites differ, and the standard method, federated averaging, loses accuracy when they do."

**[li2020fedprox]** Li et al., MLSys 2020 (FedProx). https://arxiv.org/abs/1812.06127
- Carries: FedAvg does worse when clients differ.
- Evidence (abstract): "in highly heterogeneous settings, FedProx demonstrates significantly more stable and accurate convergence behavior relative to FedAvg---improving absolute test accuracy by 22% on average".
- Fit: good.
- [ ] checked by the author

**[karimireddy2020scaffold]** Karimireddy et al., ICML 2020 (SCAFFOLD). https://arxiv.org/abs/1910.06378
- Carries: FedAvg does worse when clients differ.
- Evidence (abstract): FedAvg "suffers from 'client-drift' when the data is heterogeneous (non-iid), resulting in unstable and slow convergence".
- Fit: good for convergence. It speaks of speed and stability, not final accuracy.
- [ ] checked by the author

Note: McMahan's abstract (No. 12) says FedAvg is "robust to the unbalanced and non-IID data distributions". A
reviewer may raise it.

### 19. L42-43  "One remedy is distillation at the server, which merges what the site models have learned by using unlabelled public data."

**[lin2020feddf]** Lin et al., NeurIPS 2020 (FedDF). https://arxiv.org/abs/2006.07242
- Carries: what server distillation is.
- Evidence (abstract): "we propose ensemble distillation for model fusion, i.e. training the central classifier through unlabeled data on the outputs of the models from the clients".
- Fit: good. The paper tests image and text classification, not forecasting. It says "unlabeled", not "public".
- [ ] checked by the author

---

## Claims without a citation

| Line | Sentence | Note |
|---|---|---|
| L7-8 | "Low glucose is an immediate danger. High glucose causes damage over years." | Common clinical knowledge. Add a source if a reviewer may ask |
| L21 | "Large and varied data are hard to bring together." | Topic sentence. Carried by No. 10 and 11 |
| L24 | "Clinical cohorts are often small too." | Backed only by our own three UK cohorts in the next sentence |
| L25-26 | "A model trained on so few people can overfit, and a model trained elsewhere may not suit the local population." | Our results show the first half (ARISES, Local best round 1 to 3) |
| L40 | "Privacy rules prevent centralised training, but it shows what sharing could achieve." | Argument, no source |

## Claims from our own results (paragraphs 3 and 6)

Source file: `redo_imperial/results_runs_fl_real1/summary_real1.md` (private folder, pooled numbers only here).

| Line | Claim | Where it rests |
|---|---|---|
| L24-25 | The three UK cohorts hold 12 to 25 people | macros `data/ARISES/patients`, `data/ABC4D/patients`. T1D-UOM has 14 |
| L45-46 | 5 cohorts with 593 people, 4 with 637 | macros `data/client/patients`, `data/new/patients`, summary line 7 |
| L45, L47-48 | "between three institutions", "public datasets placed at the partner sites" | Imperial, Newcastle, UCL. The author has still to confirm the wording: three public clients ran on the UCL group's PCs, Newcastle's on a cloud GPU |
| L49-50 | "Every site that joined got a more accurate model, and the smallest sites gained the most." | summary lines 52 to 79. True for FedDF, CL and CL + pool at all horizons. FedAvg ties Local on CITY at 120 min |
| L50-51 | "Federated averaging fell short of centralised training, and distillation closed the gap." | summary lines 197 to 227 |
| L51 | "At new sites the shared models helped most at short horizons and where the site's own data were scarce." | summary lines 139 to 195 |
| L52 | "Seven days of past readings in place of six hours helped the shared models more than the single-site models." | summary lines 390 to 420. Waits on the 100-round check of the Local models |
