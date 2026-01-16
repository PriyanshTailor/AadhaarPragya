# AadhaarPragya

AadhaarPragya is a **decision intelligence and governance analytics platform** designed to transform raw Aadhaar enrolment, biometric update, and demographic update data into **actionable insights for administrators and policymakers**. The system moves beyond retrospective reporting by enabling **real-time monitoring, anomaly detection, predictive forecasting, and data-driven policy recommendations** through an interactive dashboard.

---

## 🚀 Problem Statement

The Aadhaar ecosystem generates massive volumes of transactional data every day. However, this data is often:

* Used only for **historical reporting**
* Difficult to interpret at **district and state levels**
* Lacking **predictive and early-warning capabilities**

As a result, administrators face challenges in:

* Proactively identifying service delivery gaps
* Anticipating operational stress such as overcrowding
* Understanding societal patterns like migration, inclusion barriers, and update compliance

**AadhaarPragya addresses these gaps by converting raw Aadhaar logs into real-time decision intelligence.**

---

## 🧠 Solution Overview

AadhaarPragya is a **modular, Python-based analytics system** that ingests UIDAI datasets and produces:

* Operational dashboards
* Forecasts of future demand
* District-wise inclusion and performance scores
* Automated governance and policy insights

The platform is built with a strong focus on **scalability, explainability, and administrative usability**.

---

## ✨ Key Features

### 1. Real-Time Operational Dashboard

* System-wide KPIs for enrolments, biometric updates, and demographic updates
* State-wise and district-wise activity visualizations
* Activity composition analysis

### 2. Analytical Deep Dive

* Temporal analysis (daily, weekly, monthly)
* Demographic insights across age groups
* Comparative trends across regions

### 3. Predictive Demand Forecasting

* 30-day (configurable) demand forecasting using time-series models
* Confidence intervals for projections
* Capacity risk detection when projected demand exceeds thresholds

### 4. Anomaly Detection System

* Z-score–based statistical anomaly detection
* Identification of unusual spikes or drops in daily activity
* Early warning system for operational irregularities

### 5. Governance & Societal Insights

* **Aadhaar Coverage & Inclusion Index (ACII)** to rank districts
* Classification of districts into operational phases:

  * Growth Phase
  * Mature Phase
  * Sustainment Phase
* Identification of lagging districts requiring intervention

### 6. Automated Policy Recommendations

* Rule-based policy advisory engine
* Generates targeted actions such as mobile enrolment units or update campaigns
* Priority tagging for governance action

### 7. AadhaarPragya Assistant

* Natural-language style query interface
* Allows users to ask questions like:

  * "Total enrolments in Maharashtra"
  * "Biometric updates in Pune"
  * "Show anomalies"

---

## 📊 Datasets Used

The platform uses official UIDAI datasets provided in CSV format:

1. **Enrolment Data**

   * Tracks new Aadhaar enrolments across age groups

2. **Biometric Update Data**

   * Monitors Mandatory Biometric Updates (MBU)

3. **Demographic Update Data**

   * Captures address and demographic corrections

All datasets are processed with:

* Date standardization
* Geographic normalization
* Missing value handling

---

## 🏗️ System Architecture

AadhaarPragya follows a **clean modular architecture**:

```
AadhaarPragya/
│
├── app.py                      # Streamlit application entry point
├── assets/                     # Logos and UI assets
│
├── src/
│   ├── data_loader.py          # Data ingestion and preprocessing
│   ├── analytics_engine.py     # Aggregation, KPIs, anomaly detection
│   ├── forecasting_engine.py   # Time-series forecasting and risk analysis
│   ├── insight_engine.py       # ACII calculation and societal insights
│   ├── policy_engine.py        # Automated policy recommendations
│
├── api_data_aadhar_enrolment/  # Enrolment CSV files
├── api_data_aadhar_biometric/  # Biometric update CSV files
├── api_data_aadhar_demographic/# Demographic update CSV files
│
└── README.md
```

---

## 🔬 Methodology

### Data Ingestion & Preprocessing

* Chunked CSV ingestion for large datasets
* Unified datetime parsing
* State and district normalization
* Missing value imputation

### Analytics

* Multi-level aggregation (time and geography)
* Statistical anomaly detection using Z-scores

### Forecasting

* Time-series forecasting using Prophet (fallback to linear models)
* Capacity risk analysis

### Inclusion Index (ACII)

* Composite score combining:

  * Saturation (new enrolments)
  * Freshness (biometric & demographic updates)
* Weighted scoring for governance relevance

---

## 🖥️ Tech Stack

* **Language:** Python
* **Frontend:** Streamlit
* **Visualization:** Plotly
* **Data Processing:** Pandas, NumPy
* **Forecasting:** Prophet (optional)

---

## 🎯 Target Users

* UIDAI administrators
* District and state governance officials
* Policy analysts
* Public-sector data teams

---

## 📈 Impact

AadhaarPragya enables:

* Proactive governance instead of reactive reporting
* Early detection of operational stress
* Data-backed policy interventions
* Improved Aadhaar ecosystem coverage and quality

---

## 🔮 Future Enhancements

* Real-time data streaming integration
* Advanced ML-based anomaly detection
* NLP-powered conversational analytics
* Role-based access control
* Cloud deployment for national-scale usage

---

## 📄 License

This project is intended for academic, research, and governance innovation purposes.

---

**AadhaarPragya – Turning Aadhaar data into actionable intelligence for inclusive governance.**
