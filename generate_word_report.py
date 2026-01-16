
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import os
import glob

def create_word_report():
    doc = Document()
    
    def add_black_paragraph(doc, text):
        """Helper to force black color on text runs"""
        p = doc.add_paragraph(text)
        for run in p.runs:
            run.font.color.rgb = RGBColor(0, 0, 0)
            run.font.name = 'Arial'
            run.font.size = Pt(11)
        return p
    
    # --- Style Config ---
    # Normal Text
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(11)
    font.color.rgb = RGBColor(0, 0, 0) # Force Black

    # Heading Styles (1-3)
    for i in range(1, 4):
        h_style = doc.styles[f'Heading {i}']
        h_style.font.name = 'Arial'
        h_style.font.color.rgb = RGBColor(0, 0, 0) # Force Black
        h_style.font.bold = True
        h_style.element.rPr.rFonts.set(qn('w:ascii'), 'Arial') # Robust font setting

    # Title Style
    t_style = doc.styles['Title']
    t_style.font.name = 'Arial'
    t_style.font.color.rgb = RGBColor(0, 0, 0)
    t_style.font.bold = True

    # --- Header / Title ---
    # Try to add logo
    if os.path.exists("assets/logo.png"):
        doc.add_picture("assets/logo.png", width=Inches(1.5))
        last_paragraph = doc.paragraphs[-1] 
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    heading = doc.add_heading('AadhaarPragya Project Report', 0)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # --- Section 1: Problem Statement ---
    doc.add_heading('1. Problem Statement and Approach', level=1)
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

    add_black_paragraph(doc, text_problem)

    # --- Section 2: Datasets Used ---
    doc.add_heading('2. Datasets Used', level=1)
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
   - Usage: Analyzing correction trends and migration signals (via address updates).
"""

    add_black_paragraph(doc, text_data)

    # --- Section 3: Methodology ---
    doc.add_heading('3. Methodology', level=1)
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

    add_black_paragraph(doc, text_method)

    # --- Section 4: Data Analysis and Visualisation ---
    doc.add_heading('4. Data Analysis and Visualisation', level=1)
    text_analysis = """
Key Findings:
1. Operational Phases: Districts can be distinctly classified into 'Growth Phase' (high new enrolments) or 'Sustainment Phase' (high updates). This allows for targeted resource allocation.
2. Anomaly Patterns: Spikes in Biometric Updates frequently correlate with school admission seasons (June/July).
3. Lagging Indicators: The ACII score successfully highlights districts with high enrolment but low update freshness.
"""

    add_black_paragraph(doc, text_analysis)

    # --- Section 5: Platform Screenshots ---
    doc.add_heading('5. Platform Visuals', level=1)
    doc.add_paragraph("The following screenshots demonstrate the AadhaarPragya interface:")
    
    images = glob.glob("assets/screenshots/*.png")
    if not images:
         doc.add_paragraph("(No screenshots found in assets/screenshots/)")
    
    for img_path in images:
        try:
            doc.add_paragraph(f"Screenshot: {os.path.basename(img_path)}")
            doc.add_picture(img_path, width=Inches(6.0))
            doc.add_paragraph("") # Spacing
        except Exception as e:
            doc.add_paragraph(f"Error loading image {img_path}: {e}")

    # --- Section 6: Code Appendix ---
    doc.add_page_break()
    doc.add_heading('Appendix: Source Code', level=1)
    doc.add_paragraph("Complete source code for the AadhaarPragya system.")
    
    code_files = [
        'app.py',
        'src/data_loader.py',
        'src/analytics_engine.py',
        'src/forecasting_engine.py',
        'src/insight_engine.py',
        'src/policy_engine.py'
    ]

    for filename in code_files:
        if os.path.exists(filename):
            doc.add_heading(f"File: {filename}", level=2)
            
            # Read content
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Add code block paragraph
                p = doc.add_paragraph(content)
                p.style.font.name = 'Courier New'
                p.style.font.size = Pt(9)
                p.style.font.color.rgb = RGBColor(0, 0, 0) # Force Black
                
            except Exception as e:
                doc.add_paragraph(f"Could not read file: {e}")

    # Save
    output_filename = 'AadhaarPragya_Submission_Report_v3.docx'
    try:
        doc.save(output_filename)
        print(f"Word report generated: {output_filename}")
    except PermissionError:
        print(f"Error: Could not save to {output_filename}. Please close the file if it is open.")

if __name__ == "__main__":
    create_word_report()
