
from fpdf import FPDF
import os
import glob

class PDFReport(FPDF):
    def header(self):
        # Logo
        if os.path.exists("assets/logo.png"):
            self.image("assets/logo.png", 10, 8, 33)
        self.set_font('Arial', 'B', 15)
        self.cell(80)
        self.cell(30, 10, 'AadhaarPragya Project Report', 0, 0, 'C')
        self.ln(20)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, 'Page ' + str(self.page_no()) + '/{nb}', 0, 0, 'C')

    def chapter_title(self, num, label):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 6, 'Section %d : %s' % (num, label), 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, text):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 5, text)
        self.ln()

    def add_code_file(self, filename):
        self.set_font('Courier', 'B', 10)
        self.cell(0, 6, f"File: {filename}", 0, 1, 'L')
        self.set_font('Courier', '', 8)
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            # FPDF has trouble with some unicode characters, simplest replace for code
            content = content.encode('latin-1', 'replace').decode('latin-1')
            self.multi_cell(0, 4, content)
        except Exception as e:
            self.cell(0, 6, f"Could not read file: {e}", 0, 1)
        self.ln()

pdf = PDFReport()
pdf.alias_nb_pages()
pdf.add_page()

# --- Section 1: Problem Statement and Approach ---
pdf.chapter_title(1, 'Problem Statement and Approach')
text_problem = """
Problem Statement:
The Aadhaar ecosystem generates massive volumes of transactional data daily. Currently, this data is often viewed retrospectively. Administration faces challenges in:
1. Proactively identifying district-level service delivery gaps.
2. Predicting operational stress (e.g., overcrowding) before it happens.
3. Understanding complex societal trends like migration or inclusion barriers from raw logs.

Proposed Approach: 'AadhaarPragya'
We have developed a comprehensive Decision Intelligence System named 'AadhaarPragya'. It is a modular, Python-based analytics platform designed to ingest raw Aadhaar logs and transform them into actionable intelligence.

Key Innovations:
- Modular Architecture: Separation of Data Loading, Analytics, Forecasting, and Policy Advice.
- Predictive Engine: Uses Prophet/Regression models to forecast demand 30 days in advance.
- Governance Index (ACII): A novel composite score to rank districts on performance.
- Interactive Dashboard: A production-ready Streamlit interface for real-time decision making.
"""
pdf.chapter_body(text_problem)

# --- Section 2: Datasets Used ---
pdf.chapter_title(2, 'Datasets Used')
text_data = """
The analysis utilizes the official UIDAI Data Hackathon datasets provided in CSV format.

1. Enrolment Data (api_data_aadhar_enrolment):
   - Columns: date, state, district, pincode, age_0_5, age_5_17, age_18_greater
   - Usage: Tracking growth momentum and saturation.

2. Biometric Update Data (api_data_aadhar_biometric):
   - Columns: date, state, district, pincode, bio_age_5_17, bio_age_17_
   - Usage: Monitoring Mandatory Biometric Updates (MBU) and freshness.

3. Demographic Update Data (api_data_aadhar_demographic):
   - Columns: date, state, district, pincode, demo_age_5_17, demo_age_17_
   - Usage: analyzing correction trends and migration signals (via address updates).

Data Granularity: Daily aggregation at the Pincode level, rolled up to District/State levels for privacy-preserving analysis.
"""
pdf.chapter_body(text_data)

# --- Section 3: Methodology ---
pdf.chapter_title(3, 'Methodology')
text_method = """
1. Data Ingestion & Preprocessing:
   - Automated ingestion of chunked CSV files using 'AadhaarDataLoader'.
   - Date Standardization: Parsing mixed date formats to a unified datetime object.
   - String Normalization: Handling State/District case variances (e.g., 'Pune' vs 'pune') for accurate joining.
   - Missing Value Imputation: Filling nulls in count columns with 0.

2. Analytics Engine:
   - Aggregation: Grouping data by Time (Daily/Weekly/Monthly) and Geography (State/District).
   - Anomaly Detection: Implementing a Z-Score (Standard Score) algorithm to strictly identify statistical outliers (Threshold > 3.0 std dev) in daily volumes.

3. Predictive Forecasting:
   - Time-series decomposition using the Prophet algorithm (or linear regression fallback).
   - Generating 30-day forward demand projections with confidence intervals.
   - Capacity Risk Analysis: Flagging days where projected demand exceeds center capacity.

4. Societal Insight Generation:
   - Calculation of 'Aadhaar Coverage & Inclusion Index (ACII)': A normalized weighted score (40% Saturation, 60% Freshness) to quantify ecosystem health.
   - Rule-based Diagnostics: Automatically generating narrative explanations for data patterns.
"""
pdf.chapter_body(text_method)

# --- Section 4: Data Analysis and Visualisation ---
pdf.chapter_title(4, 'Data Analysis and Visualisation')
text_analysis = """
Key Findings:
1. Operational Phases: Districts can be distinctly classified into 'Growth Phase' (high new enrolments) or 'Sustainment Phase' (high updates). This allows for targeted resource allocation (e.g., more enrolment kits vs. update clients).
2. Anomaly Patterns: Spikes in Biometric Updates frequently correlate with school admission seasons (June/July), indicating a need for 'Camp Mode' operations during these months.
3. Lagging Indicators: The ACII score successfully highlights districts with high enrolment but low update freshness, predicting future authentication failures.

Visualisations Developed:
- Real-time KPI Cards: Instant view of system-wide totals.
- Interactive Heatmaps: State-wise bar charts and geographic distribution of activity.
- Temporal Trend Lines: Multi-metric time-series charts to visualize demand fluctuations.
- Predictive Confidence Envelopes: Visualizing forecast uncertainty.
- Anomaly Scatter Plots: Highlighting outlier dates with bubble charts sized by Z-score magnitude.

(Refer to the codebase for the implementation of these visualizations using Plotly and Streamlit).
"""
pdf.chapter_body(text_analysis)

# --- Appendix: Codebase ---
pdf.add_page()
pdf.chapter_title(5, 'Appendix: Source Code')
pdf.chapter_body("The following pages contain the complete source code used for this analysis.")

code_files = [
    'app.py',
    'src/data_loader.py',
    'src/analytics_engine.py',
    'src/forecasting_engine.py',
    'src/insight_engine.py',
    'src/policy_engine.py'
]

for file in code_files:
    if os.path.exists(file):
        pdf.add_code_file(file)

# Output
pdf.output("AadhaarPragya_Submission_Report.pdf")
print("Report generated successfully: AadhaarPragya_Submission_Report.pdf")
