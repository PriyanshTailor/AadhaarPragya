
import pandas as pd
import os
import glob
from datetime import datetime

class AadhaarDataLoader:
    def __init__(self, base_path):
        self.base_path = base_path
        self.enrolment_path = os.path.join(base_path, 'api_data_aadhar_enrolment')
        self.biometric_path = os.path.join(base_path, 'api_data_aadhar_biometric')
        self.demographic_path = os.path.join(base_path, 'api_data_aadhar_demographic')

    def _read_csv_chunks(self, directory):
        """Helper to read and concatenate all CSV files in a directory."""
        all_files = glob.glob(os.path.join(directory, "*.csv"))
        if not all_files:
            print(f"Warning: No CSV files found in {directory}")
            return pd.DataFrame()
        
        df_list = []
        for filename in all_files:
            try:
                # Optimized reading
                df = pd.read_csv(filename, dtype={'pincode': str})
                df_list.append(df)
            except Exception as e:
                print(f"Error reading {filename}: {e}")
        
        if not df_list:
            return pd.DataFrame()
            
        return pd.concat(df_list, ignore_index=True)

    def _clean_dataframe(self, df):
        """Standard preprocessing for all datasets."""
        if df.empty:
            return df
            
        # Parse date
        # Assuming date format is like '01-03-2025' based on EDA
        try:
            df['date'] = pd.to_datetime(df['date'], format='%d-%m-%Y', errors='coerce')
        except Exception:
            # Fallback for mixed formats
            df['date'] = pd.to_datetime(df['date'], errors='coerce')

        # Normalize strings
        for col in ['state', 'district']:
            if col in df.columns:
                df[col] = df[col].astype(str).str.strip().str.title()
        
        # Fill numeric NaNs with 0
        numeric_cols = df.select_dtypes(include=['number']).columns
        df[numeric_cols] = df[numeric_cols].fillna(0)

        return df

    def load_enrolment_data(self):
        print("Loading Enrolment Data...")
        df = self._read_csv_chunks(self.enrolment_path)
        df = self._clean_dataframe(df)
        # Rename metric columns for clarity if needed, or keep as is
        # age_0_5, age_5_17, age_18_greater are already descriptive
        return df

    def load_biometric_data(self):
        print("Loading Biometric Data...")
        df = self._read_csv_chunks(self.biometric_path)
        df = self._clean_dataframe(df)
        return df

    def load_demographic_data(self):
        print("Loading Demographic Data...")
        df = self._read_csv_chunks(self.demographic_path)
        df = self._clean_dataframe(df)
        return df

if __name__ == "__main__":
    # Test the loader
    loader = AadhaarDataLoader(r"C:\Users\Priyansh\uidai_data")
    
    enrol_df = loader.load_enrolment_data()
    print(f"Enrolment Data: {enrol_df.shape}")
    print(enrol_df.head())
    
    bio_df = loader.load_biometric_data()
    print(f"Biometric Data: {bio_df.shape}")
    
    demo_df = loader.load_demographic_data()
    print(f"Demographic Data: {demo_df.shape}")
