# Project 2: Oncology Companion Diagnostic Analytics — Biomarker Reflex Testing & Concordance

**Author:** Nicholas Steven | github.com/nicholasstevenr
**Tools:** Python · NumPy · Matplotlib · SPC (XmR + p-chart)
**Domain:** Precision Oncology · Companion Diagnostics · Roche VENTANA & Foundation Medicine

---

## Business Context

Roche Canada's oncology diagnostics portfolio — including VENTANA PD-L1/HER2/Ki-67 IHC assays, the cobas BRCA/EGFR/ALK companion diagnostic platform, and Foundation Medicine comprehensive genomic profiling — underpins precision oncology treatment selection across breast, lung, GI, and GU malignancies. Biomarker reflex test completion rate — the proportion of eligible oncology cases receiving the indicated companion diagnostic test — is the primary market penetration and clinical appropriateness metric, directly linked to therapy access for patients eligible for targeted therapies and immunotherapy.

Inter-laboratory concordance rate for HER2, PD-L1, and BRCA assays — the proportion of cases where parallel testing results agree between laboratories — is the primary analytical quality metric, essential for Roche's regulatory submissions, Health Canada companion diagnostic labelling, and CADTH technology assessment submissions.

---

## Analytic Approach

**Chart 1 — Biomarker Reflex Test Completion XmR (X-bar = 72.4%):**
Monthly proportion of eligible oncology cases (confirmed malignancy with a guideline-indicated biomarker test) for which the reflex test was completed, aggregated across HER2 (breast), PD-L1 (lung/TNBC), BRCA (ovarian/breast), and MSI/TMB (CRC/pan-tumour) indications. XmR sigma estimated from MR-bar / 1.128. Three OOC signals:

- **M5 (below LCL):** COVID-19 pathology lab deferred biopsies and specimen backlog — surgical biopsy procedures were suspended or dramatically reduced across Ontario hospitals during the pandemic first wave, and pathology laboratory capacity was redirected to COVID-19 testing. Reflex test completion dropped to 54.2% — 18 points below the stable baseline.
- **M14 (above UCL):** Roche Foundation Medicine CDx reflex testing protocol launch — a systematic oncology quality initiative establishing automatic reflex companion diagnostic testing for all eligible new cancer diagnoses, co-implemented with oncology pharmacy and pathology, drove reflex completion to 86.8% — a new, sustained operating level above the UCL.
- **M22 (below LCL):** Respiratory surge laboratory reallocation — pathology and molecular laboratory resources were diverted to infectious disease testing during the respiratory surge, compressing capacity for oncology biomarker testing and driving reflex completion back below the lower control limit.

**Chart 2 — HER2/PD-L1/BRCA Concordance Rate p-Chart (p-bar = 88.4%, n = 400/month):**
Inter-laboratory concordance defined as proportion of proficiency testing cases where participating laboratory results agree with reference laboratory reference calls, assessed monthly through the Ontario Tumour Bank / EQAS proficiency programme. Binomial limits applied. Three OOC signals:

- **M6 (below LCL):** COVID-19 pathologist shortage and remote review quality gaps — senior pathologist capacity reductions during the pandemic created greater reliance on junior pathologists for biomarker scoring. Remote digital review (without validated digital pathology calibration) introduced inter-reader variability, dropping concordance to 80.4%.
- **M15 (above UCL):** Roche VENTANA IQ SYNERGY AI-assisted biomarker scoring calibration — systematic rollout of AI-assisted PD-L1 and HER2 scoring calibration tools across participating Ontario pathology departments, standardising scoring thresholds and reducing inter-reader variability, drove concordance to 94.8% — the highest sustained level in the 24-month series.
- **M23 (below LCL):** New pathologist credentialing cohort variability — an annual intake of newly credentialled pathologists beginning independent practice introduced a transient concordance reduction associated with the learning curve on quantitative biomarker threshold scoring before reaching programme-wide calibration standards.

---

## Key Findings

| Event | Chart | Direction | Magnitude |
|---|---|---|---|
| COVID pathology deferred biopsies | XmR | -below LCL | -18.2pp |
| Foundation Medicine CDx reflex protocol | XmR | +above UCL | +14.4pp |
| Respiratory surge lab reallocation | XmR | -below LCL | -14.0pp |
| COVID pathologist shortage + remote review | p-chart | -below LCL | -8.0pp |
| VENTANA IQ SYNERGY AI scoring calibration | p-chart | +above UCL | +6.4pp |
| New pathologist credentialing cohort | p-chart | -below LCL | -6.8pp |

The Foundation Medicine CDx reflex protocol signal (+14.4pp above UCL) provides Roche Canada with quantified evidence of systematic CDx programme implementation impact, directly applicable to CADTH companion diagnostic labelling submissions and provincial oncology formulary access discussions.

---

## Relevance to Roche Canada

This framework supports Roche Canada's oncology diagnostics, Navify Oncology Hub, and Foundation Medicine Canada teams: CDx reflex programme effectiveness measurement, VENTANA AI-assisted scoring clinical validation, concordance programme quality reporting, and CADTH/HC companion diagnostic regulatory submissions. The methodology is applicable to CIHI CCMDB, Ontario Cancer Registry, CCO and Cancer Quality Ontario benchmarking datasets.
