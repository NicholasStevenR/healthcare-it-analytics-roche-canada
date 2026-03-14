# Project 1: Lab TAT Analytics — Specimen Processing & STAT Order Compliance Monitoring

**Author:** Nicholas Steven | github.com/nicholasstevenr
**Tools:** Python · NumPy · Matplotlib · SPC (XmR + p-chart)
**Domain:** Laboratory Diagnostics · Clinical Operations · Roche cobas Platform Analytics

---

## Business Context

Roche Canada's diagnostics division — anchored by the cobas modular analyser platform — serves hospital laboratories and independent reference labs across Canada with chemistry, haematology, microbiology, and molecular diagnostic solutions. Laboratory turnaround time (TAT) from specimen receipt to verified result is the primary operational performance metric for hospital laboratories, directly linked to clinical decision-making speed, ED flow, ICU management, and patient length of stay. STAT order 2-hour TAT compliance — the proportion of urgent orders completed within a 2-hour window — is the primary patient safety metric for time-critical clinical decisions.

Both metrics experienced significant disruption during the COVID-19 pandemic and the subsequent respiratory surge, requiring statistical decomposition to separate assignable events from the stable operating baseline and to quantify the impact of cobas platform investments and Navify digital workflow tools.

---

## Analytic Approach

**Chart 1 — Specimen Processing TAT XmR (X-bar = 18.4 hours):**
Monthly mean TAT from specimen receipt to verified result release, aggregated across chemistry, haematology, microbiology, and molecular testing streams. XmR control limits derived from MR-bar / 1.128 sigma. Three OOC signals:

- **M5 (above UCL):** COVID-19 lab staffing shortages and specimen backlog — laboratory technologist staff reductions (isolation, childcare, illness) combined with dramatically increased specimen volumes (COVID PCR testing burden) created a severe processing backlog, driving mean TAT to 28.4 hours — 10 hours above the stable baseline.
- **M14 (below LCL):** cobas 8000 modular analyser deployment combined with Roche Navify workflow automation — the cobas 8000 system's parallel processing capacity reduced chemistry and haematology cycle times while the Navify laboratory information management integration eliminated manual result verification bottlenecks, driving TAT to a new, lower stable level of 12.2 hours.
- **M22 (above UCL):** Respiratory virus season multiplex PCR testing volume surge — co-circulation of RSV, influenza A/B, and SARS-CoV-2 drove a dramatic increase in respiratory multiplex molecular testing demand, overwhelming laboratory processing capacity and driving TAT back above the upper control limit.

**Chart 2 — STAT 2-Hour TAT Compliance p-Chart (p-bar = 84.2%, n = 600/month):**
Proportion of STAT-flagged orders completed within the 2-hour institutional target. Binomial limits applied. Three OOC signals:

- **M6 (below LCL):** COVID-19 lab disruption and staffing shortage — concurrent reduction in laboratory technologist capacity and surge in STAT order volumes during the pandemic first wave dropped STAT compliance to 72.2%, 12 points below the lower control limit.
- **M15 (above UCL):** Roche Navify Digital Pathology integrated STAT priority routing — automated STAT order prioritisation within the Navify LIS integration, combined with real-time queue visibility for bench technologists, drove STAT compliance to 92.4% — a new, sustained performance level above the UCL.
- **M23 (below LCL):** Respiratory surge STAT volume overwhelm — the respiratory multiplex PCR volume surge increased STAT molecular orders significantly, overwhelming the priority routing capacity designed for routine STAT chemistry and haematology volumes, temporarily depressing compliance below the lower control limit.

---

## Key Findings

| Event | Chart | Direction | Magnitude |
|---|---|---|---|
| COVID lab staffing + specimen backlog | XmR | +above UCL | +10.0h |
| cobas 8000 + Navify workflow deployment | XmR | -below LCL | -6.2h |
| Respiratory surge multiplex PCR spike | XmR | +above UCL | +6.4h |
| COVID lab disruption + staffing shortage | p-chart | -below LCL | -12.0pp |
| Navify STAT priority routing | p-chart | +above UCL | +8.2pp |
| Respiratory surge STAT volume overwhelm | p-chart | -below LCL | -10.8pp |

The cobas 8000 + Navify signal (-6.2h TAT, sustained) provides Roche Canada with a statistically validated outcome for its laboratory productivity value proposition in hospital RFPs and equipment procurement discussions.

---

## Relevance to Roche Canada

This analytics framework supports Roche Canada's laboratory solutions and Navify digital health teams: cobas platform performance benchmarking, Navify LIS integration value demonstration, laboratory productivity KPI reporting for hospital partners, and IQVIA/KLAS competitive positioning. The methodology is applicable to CIHI laboratory benchmark datasets, Ontario Agency for Health Protection and Promotion (OAHPP) testing surveillance, and provincial laboratory quality reporting frameworks.
