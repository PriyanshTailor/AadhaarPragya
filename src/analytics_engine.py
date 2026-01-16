
import pandas as pd
import numpy as np

class AadhaarAnalytics:
    def __init__(self, enrol_df, bio_df, demo_df):
        self.enrol_df = enrol_df
        self.bio_df = bio_df
        self.demo_df = demo_df

    def get_summary_stats(self):
        """Returns total counts for key metrics."""
        stats = {}
        
        # Enrolments
        if not self.enrol_df.empty:
            stats['total_enrolments'] = (
                self.enrol_df['age_0_5'].sum() + 
                self.enrol_df['age_5_17'].sum() + 
                self.enrol_df['age_18_greater'].sum()
            )
        else:
            stats['total_enrolments'] = 0

        # Biometric Updates
        if not self.bio_df.empty:
            stats['total_bio_updates'] = (
                self.bio_df['bio_age_5_17'].sum() + 
                self.bio_df['bio_age_17_'].sum()
            )
        else:
            stats['total_bio_updates'] = 0

        # Demographic Updates
        if not self.demo_df.empty:
            stats['total_demo_updates'] = (
                self.demo_df['demo_age_5_17'].sum() + 
                self.demo_df['demo_age_17_'].sum()
            )
        else:
            stats['total_demo_updates'] = 0
            
        return stats

    def get_temporal_trends(self, freq='M'):
        """Aggregates all datasets by time frequency (M=Monthly, W=Weekly, etc.)."""
        # Aggregate Enrolment
        enrol_trend = pd.DataFrame()
        if not self.enrol_df.empty:
            enrol_trend = self.enrol_df.groupby(pd.Grouper(key='date', freq=freq))[[
                'age_0_5', 'age_5_17', 'age_18_greater'
            ]].sum()
            enrol_trend['total_enrolment'] = enrol_trend.sum(axis=1)

        # Aggregate Bio
        bio_trend = pd.DataFrame()
        if not self.bio_df.empty:
            bio_trend = self.bio_df.groupby(pd.Grouper(key='date', freq=freq))[[
                'bio_age_5_17', 'bio_age_17_'
            ]].sum()
            bio_trend['total_bio'] = bio_trend.sum(axis=1)

        # Aggregate Demo
        demo_trend = pd.DataFrame()
        if not self.demo_df.empty:
            demo_trend = self.demo_df.groupby(pd.Grouper(key='date', freq=freq))[[
                'demo_age_5_17', 'demo_age_17_'
            ]].sum()
            demo_trend['total_demo'] = demo_trend.sum(axis=1)

        result = pd.concat([enrol_trend, bio_trend, demo_trend], axis=1).fillna(0)
        return result

    def get_geo_distribution(self, level='state'):
        """Aggregates data by State or District."""
        group_cols = [level]
        
        # Helper to group and sum
        def group_and_sum(df, prefix):
            if df.empty: return pd.DataFrame()
            # Select numeric columns only
            numeric_cols = df.select_dtypes(include='number').columns
            grouped = df.groupby(group_cols)[numeric_cols].sum()
            # Rename columns to avoid collision
            grouped.columns = [f"{prefix}_{col}" for col in grouped.columns]
            return grouped

        enrol_geo = group_and_sum(self.enrol_df, 'enrol')
        bio_geo = group_and_sum(self.bio_df, 'bio')
        demo_geo = group_and_sum(self.demo_df, 'demo')

        # Merge all
        result = pd.concat([enrol_geo, bio_geo, demo_geo], axis=1).fillna(0)
        
        # Calculate totals
        result['total_activity'] = (
            result.get('enrol_age_0_5', 0) + result.get('enrol_age_5_17', 0) + result.get('enrol_age_18_greater', 0) +
            result.get('bio_bio_age_5_17', 0) + result.get('bio_bio_age_17_', 0) +
            result.get('demo_demo_age_5_17', 0) + result.get('demo_demo_age_17_', 0)
        )
        
        return result.sort_values('total_activity', ascending=False)

    def detect_anomalies(self, df_type='enrolment', metric='total', threshold=3):
        """
        Detects daily outliers using Z-Score.
        df_type: 'enrolment', 'biometric', 'demographic'
        """
        df = None
        cols = []
        
        if df_type == 'enrolment':
            df = self.enrol_df.copy()
            cols = ['age_0_5', 'age_5_17', 'age_18_greater']
        elif df_type == 'biometric':
            df = self.bio_df.copy()
            cols = ['bio_age_5_17', 'bio_age_17_']
        else:
            df = self.demo_df.copy()
            cols = ['demo_age_5_17', 'demo_age_17_']

        if df is None or df.empty:
            return pd.DataFrame()

        # Calculate daily total for the Metric
        daily_stats = df.groupby('date')[cols].sum().sum(axis=1).reset_index(name='value')
        
        # Calculate Z-Score
        daily_stats['mean'] = daily_stats['value'].mean()
        daily_stats['std'] = daily_stats['value'].std()
        
        if daily_stats['std'].iloc[0] == 0:
            daily_stats['z_score'] = 0
        else:
            daily_stats['z_score'] = (daily_stats['value'] - daily_stats['mean']) / daily_stats['std']
        
        # Filter anomalies
        anomalies = daily_stats[np.abs(daily_stats['z_score']) > threshold]
        return anomalies

if __name__ == "__main__":
    # Test stub
    pass
