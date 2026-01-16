
import pandas as pd

class PolicyAdvisor:
    def __init__(self, insights_df):
        self.insights_df = insights_df

    def generate_recommendations(self):
        """
        Scans district insights to generate targeted policy interventions.
        Returns: DataFrame with [District, Issue, Priority, Recommendation]
        """
        recs = []
        
        if self.insights_df.empty:
            return pd.DataFrame()

        for index, row in self.insights_df.iterrows():
            district = row['district'] if 'district' in row else index[1] # Handle multi-index
            state = row['state'] if 'state' in row else index[0]
            score = row.get('acii_score', 0)
            phase = row.get('operational_phase', '')
            
            # Logic Rule 1: Lagging Coverage
            if score < 30:
                recs.append({
                    'District': district,
                    'State': state,
                    'Issue': 'Critical Coverage Gap',
                    'Priority': 'High (P0)',
                    'Action': 'Deploy 5 Mobile Enrolment Units & Launch Awareness Camp.'
                })
            
            # Logic Rule 2: High Enrolment Load
            elif "Growth Phase" in phase:
                recs.append({
                    'District': district,
                    'State': state,
                    'Issue': 'High Enrolment Surge',
                    'Priority': 'Medium (P1)',
                    'Action': 'Open 2 temporary Ask Centers to manage footfall.'
                })
                
            # Logic Rule 3: Zero Biometric Maintenance
            if row.get('freshness_score', 0) < 10:
                recs.append({
                    'District': district,
                    'State': state,
                    'Issue': 'Low Biometric Freshness',
                    'Priority': 'Medium (P1)',
                    'Action': 'Mandate School Update Camps for ages 5 & 15.'
                })
                
        return pd.DataFrame(recs)

    def check_system_alerts(self, daily_aggregates):
        """
        Checks for real-time operational alerts.
        """
        alerts = []
        # Mock logic as daily_aggregates might be complex to pass fully
        # In real-time, this would check the last 24h of data
        return alerts

