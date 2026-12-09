# Cover letter — npj Digital Medicine

Institute of Health Informatics
University College London
222 Euston Road, London NW1 2DA, United Kingdom

[Date]

Dear Editors,

Please consider our manuscript, "Benchmarking federated and meta-learned blood glucose forecasting across sites with a live four-institution deployment", for publication as an Article in *npj Digital Medicine*.

Glucose forecasting from continuous glucose monitoring is moving into products, and every group building one meets the same wall. A model is only as broad as the dataset it was trained on, and the datasets that would broaden it cannot be pooled. Federated learning has been proposed as the way round this for years, but for this task it has stayed a paper exercise: simulated on one machine, with no test of how the shared model fares on a cohort the federation never saw.

The manuscript settles two practical questions for a consortium weighing federation. Which training rule to use, since the choice decides whether federation beats each site training alone. And what a new site should do with the shared model, since adapting it on a small share of the site's own patients turns out to be enough. It also shows the federation running across four universities in separate administrative domains, which to our knowledge is the first such run on real patient data for this task. The option is demonstrated, not proposed. The tooling is deliberately light, so a small clinic could join without dedicated infrastructure.

This sits at the centre of the journal's scope: a validated machine learning model built on wearable sensor data, with the governance and security question of cross-institution training answered by design. The audience we have in mind is the clinicians and informaticians who decide whether their institution joins a data federation. The code and five of the seven cohorts are public, so the benchmark can be reproduced and the federation extended.

The manuscript is not published and is not under consideration elsewhere, and no related manuscript is in press or under review. All authors have approved the submission. Published work by some of the authors on centralised meta-learning for glucose forecasting is cited and used as a comparator. The study is a secondary analysis of de-identified data, approved by the University College London Institute of Health Informatics Local Research Ethics Committee (Project ID 1665). Funding and competing interests are declared in full in the submission form. In brief, one author (J.S.) is a founder of FLock.io, a federated learning company, and L.Q.'s PhD studentship is part-funded by FLock.io and Moorfields Eye Hospital NHS Foundation Trust. No FLock.io software was used and the company had no role in the study.

We have no reviewer preferences or exclusions.

Corresponding author: Dr Kezhi Li, Institute of Health Informatics, University College London, ken.li@ucl.ac.uk.

Yours sincerely,

Kezhi Li, on behalf of all authors
Luyuan Qi, Paul Taylor, Rui Sun, Taiyu Zhu, Simon Harper, Jiahao Sun, Pantelis Georgiou and Kezhi Li

---

## Before sending (delete this section)

- Fill in the date.
- If a medRxiv preprint goes up before submission, add one sentence saying so.
- The form's funding and competing-interests entries, and the manuscript's own sections, are in `statements.md`.
- The letter leans on the live four-institution run. That claim must be true at submission; the live rerun is still open in `reviews/REQUIRED_FROM_YOU.md` item 13.
