# CodeAlpha Data Science Internship — Task 2
# 📈 Unemployment Analysis with Python

[![Python Version](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Framework](https://img.shields.io/badge/Library-Pandas%20%7C%20Matplotlib%20%7C%20Seaborn-orange.svg)](https://pandas.pydata.org/)
[![Status](https://img.shields.io/badge/Status-Completed-success.svg)]()

---

## 📌 Project Overview
This repository contains the complete implementation for **Task 2: Unemployment Analysis with Python** developed as part of the **CodeAlpha Data Science Internship program**.

The objective of this project is to perform comprehensive exploratory data analysis, timeline modeling, and regional socio-economic assessment of unemployment trends in India, with special emphasis on the economic disruption triggered by the **COVID-19 national lockdown** (March – May 2020).

---

## 📂 Repository Structure

```
CodeAlpha_UnemploymentAnalysis/
├── data/
│   ├── Unemployment_in_India.csv          # Urban & Rural segmented unemployment dataset
│   └── Unemployment_Rate_upto_11_2020.csv  # Monthly state-wise rate dataset across 2020
├── outputs/
│   └── figures/                           # High-resolution generated analytical charts
│       ├── unemployment_trend_timeline.png# National unemployment timeline & lockdown spike
│       ├── covid_lockdown_impact.png      # Pre-Lockdown vs. Lockdown state-wise comparison
│       ├── state_wise_unemployment.png    # Ranked average unemployment across Indian states
│       ├── urban_vs_rural_comparison.png  # Urban vs. Rural unemployment & LPR dynamics
│       ├── regional_correlation_heatmap.png # Correlation matrix of macroeconomic factors
│       └── labour_participation_vs_unemployment.png # LPR vs. Unemployment scatter plot
├── unemployment_analysis.py               # Complete Python analysis & reporting pipeline
├── Unemployment_Analysis_with_Python.ipynb# Interactive Jupyter Notebook with rich visuals
├── requirements.txt                       # Project dependencies
└── README.md                              # Comprehensive project documentation
```

---

## 🔬 Key Analytical Findings

1. **COVID-19 Lockdown Shockwave:**
   - Pre-Lockdown National Average Unemployment: **8.97%**
   - Lockdown Peak National Average Unemployment (Apr–May 2020): **19.27%** (A sharp spike of **+10.30%**).
   - Post-Lockdown / Unlock Phase: Recovered down to **10.48%**.

2. **Urban vs. Rural Disparity:**
   - **Urban Average Unemployment:** **13.04%**
   - **Rural Average Unemployment:** **9.61%**
   - *Key Driver:* Rural regions benefited from agriculture continuity and the expansion of the MGNREGS safety net, whereas urban informal workers faced direct stoppage of construction and service sector jobs.

3. **Most Severely Impacted States:**
   - States with the highest average unemployment during 2020 include **Tripura**, **Haryana**, **Jammu & Kashmir**, **Jharkhand**, and **Bihar**.

---

## 💡 Economic & Social Policy Insights

- **Urban Employment Guarantee Scheme (UEGS):** Enacting a structured safety net for urban informal workers equivalent to rural MGNREGS.
- **MSME Liquidity Subsidies:** Immediate credit relief and wage-support subsidies to prevent permanent closure of small businesses during crisis periods.
- **Migrant Worker Portability:** Strengthening decentralized registration and the nationwide portability of social security and food entitlements (One Nation One Ration Card).

---

## 🚀 Getting Started & Execution

### 1. Prerequisites & Environment Setup
Clone this repository:
```bash
git clone https://github.com/<your-username>/CodeAlpha_UnemploymentAnalysis.git
cd CodeAlpha_UnemploymentAnalysis
```

Install requirements:
```bash
pip install -r requirements.txt
```

### 2. Run the Complete Analysis Script
Executes all cleaning steps, computes statistical summaries, outputs policy insights, and exports all high-resolution figures:
```bash
python unemployment_analysis.py
```

### 3. Open the Interactive Jupyter Notebook
```bash
jupyter lab Unemployment_Analysis_with_Python.ipynb
```

---

## 📊 Visualizations Showcase

All generated figures are saved in `outputs/figures/`:
1. `unemployment_trend_timeline.png` — Historical timeline illustrating the lockdown unemployment surge.
2. `covid_lockdown_impact.png` — Comparative bar chart of Pre-Lockdown vs. Lockdown rates across top states.
3. `state_wise_unemployment.png` — Ranked horizontal chart across all Indian states/UTs.
4. `urban_vs_rural_comparison.png` — Dual-chart breakdown of urban vs. rural rate & labour participation dynamics.
5. `regional_correlation_heatmap.png` — Correlation matrix between unemployment, employed workforce, and LPR.
6. `labour_participation_vs_unemployment.png` — Scatter analysis with trendlines across Indian geographical zones.

---

## 📄 Internship Submission Details & LinkedIn Post

- **Domain:** Data Science
- **Organization:** CodeAlpha ([www.codealpha.tech](https://www.codealpha.tech))
- **Task:** Task 2 — Unemployment Analysis with Python
- **GitHub Repository Name:** `CodeAlpha_UnemploymentAnalysis`

### Suggested LinkedIn Post Template:
```text
Thrilled to share that I have completed Task 2: Unemployment Analysis with Python as part of my Data Science Internship with @CodeAlpha! 📊🇮🇳

📈 In this project, I performed comprehensive Exploratory Data Analysis (EDA) and visual analytics on Indian unemployment trends to assess the socio-economic impact of the COVID-19 pandemic.

Key Highlights:
✅ Data cleaning and temporal segmentation (Pre-Lockdown, Lockdown Peak, and Unlock/Recovery)
✅ Quantified the 10.3% national unemployment rate surge during the March–May 2020 national lockdown
✅ Conducted Urban vs. Rural vulnerability comparisons and state-wise impact rankings
✅ Formulated data-backed economic policy recommendations for labor market resilience

🔗 GitHub Repository: https://github.com/<your-username>/CodeAlpha_UnemploymentAnalysis

Thank you @CodeAlpha for this valuable opportunity! 🎓🚀

#CodeAlpha #DataScience #UnemploymentAnalysis #Python #DataAnalytics #Pandas #Seaborn #Internship #AI #Economics
```

---

## 📜 License
This project is open-source under the [MIT License](LICENSE).
