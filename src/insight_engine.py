
import pandas as pd
import numpy as np

class SocietalScanner:
    def __init__(self, enrol_df, bio_df, demo_df):
        self.enrol_df = enrol_df
        self.bio_df = bio_df
        self.demo_df = demo_df

    def calculate_inclusion_index(self):
        """
        Calculates a composite 'Aadhaar Coverage & Inclusion Index' (ACII) for each district.
        Factors:
        - Saturation Momentum: New enrolments (normalized)
        - Update Freshness: Rate of biometric/demographic updates (indicates active usage)
        - Accessibility: Derived from activity density
        """
        # Aggregate totals by district
        e_counts = self.enrol_df.groupby(['state', 'district']).sum(numeric_only=True).sum(axis=1)
        b_counts = self.bio_df.groupby(['state', 'district']).sum(numeric_only=True).sum(axis=1)
        d_counts = self.demo_df.groupby(['state', 'district']).sum(numeric_only=True).sum(axis=1)
        
        # Merge into a single DF
        df = pd.DataFrame({'enrolment': e_counts, 'biometric': b_counts, 'demographic': d_counts}).fillna(0)
        
        if df.empty:
            return pd.DataFrame()

        # Normalize metrics (Min-Max Scaling to 0-100 score)
        def normalize(series):
            return 100 * (series - series.min()) / (series.max() - series.min() + 1e-9)

        df['saturation_score'] = normalize(df['enrolment'])
        df['freshness_score'] = normalize(df['biometric'] + df['demographic'])
        
        # Composite Index (Weighted)
        # 40% Saturation (New coverage), 60% Freshness (Maintenance of quality)
        df['acii_score'] = (0.4 * df['saturation_score']) + (0.6 * df['freshness_score'])
        
        return df.sort_values('acii_score', ascending=False)

    def determine_operational_phase(self, row):
        """Classifies a district's phase based on Enrolment vs Update ratio."""
        e = row['enrolment']
        u = row['biometric'] + row['demographic']
        total = e + u + 1e-9
        
        enrol_ratio = e / total
        
        if enrol_ratio > 0.6:
            return "Growth Phase (High New Enrolments)"
        elif enrol_ratio < 0.2:
            return "Sustainment Phase (Maintenance Mode)"
        else:
            return "Mature Phase (Balanced Activity)"

    def get_district_insights(self):
        """Returns the main insights dataframe."""
        df = self.calculate_inclusion_index()
        if df.empty: return df
        
        df['operational_phase'] = df.apply(self.determine_operational_phase, axis=1)
        return df

    def diagnose_anomaly(self, anomaly_row):
        """
        Generates a narrative for a specific anomaly.
        Input: row with 'date', 'value', 'z_score'
        """
        z = anomaly_row.get('z_score', 0)
        date = pd.to_datetime(anomaly_row.get('date'))
        val = anomaly_row.get('value', 0)
        
        narrative = f"Unusual activity detected on {date.strftime('%Y-%m-%d')}."
        
        if z > 0:
            narrative += f" Volume was {z:.1f} standard deviations ABOVE normal."
            # Heuristic checks
            if date.month in [6, 7]:
                narrative += " Likely correlated with School Admission season."
            elif date.month == 3:
                narrative += " Possible financial year-end update rush."
        else:
            narrative += f" Volume was {abs(z):.1f} standard deviations BELOW normal."
            if date.weekday() == 6: # Sunday
                narrative += " Likely due to weekend center closures."
        
        return narrative
