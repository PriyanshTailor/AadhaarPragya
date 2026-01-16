
import pandas as pd
import numpy as np
from datetime import timedelta

class AadhaarForecaster:
    def __init__(self):
        self.model = None
        self.mode = "simple" # 'prophet' or 'simple'

    def _prepare_data(self, df, metric_col):
        """Aggregates data to daily level for forecasting."""
        daily = df.groupby('date')[metric_col].sum().reset_index()
        daily.columns = ['ds', 'y']
        return daily

    def forecast_demand(self, df, metric_col, days=30):
        """
        Generates a 30-day forecast.
        Returns: DataFrame with ['ds', 'yhat', 'yhat_lower', 'yhat_upper', 'type']
                 type is 'history' or 'forecast'
        """
        data = self._prepare_data(df, metric_col)
        if data.empty:
            return pd.DataFrame()

        # Try using Prophet (Best for time series)
        try:
            from prophet import Prophet
            m = Prophet(daily_seasonality=True, yearly_seasonality=False)
            m.fit(data)
            future = m.make_future_dataframe(periods=days)
            forecast = m.predict(future)
            
            # Format output
            result = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].copy()
            result['type'] = 'forecast'
            
            # Mark history
            result.loc[result['ds'].isin(data['ds']), 'type'] = 'history'
            # For history, use actual values where available? 
            # Actually, standard practice is to show model fit vs actuals.
            # But to keep it simple for UI:
            
            # Combine Actuals with Forecast
            # We will return the full forecast data, UI can overlay actuals.
            
            return result
            
        except ImportError:
            # Fallback: Simple Linear Regression / Moving Average Trend
            print("Target: Prophet not installed. Using simple projection.")
            return self._simple_forecast(data, days)
        except Exception as e:
            print(f"Forecasting Error: {e}. Using fallback.")
            return self._simple_forecast(data, days)

    def _simple_forecast(self, data, days):
        """Fallback method using numpy polyfit (linear trend)."""
        # Convert dates to ordinal for regression
        data['ds_ordinal'] = pd.to_datetime(data['ds']).map(pd.Timestamp.toordinal)
        
        # Fit Linear Regression (Degree 1)
        if len(data) > 1:
            z = np.polyfit(data['ds_ordinal'], data['y'], 1)
            p = np.poly1d(z)
            
            # Create Future Dates
            last_date = data['ds'].max()
            future_dates = [last_date + timedelta(days=i) for i in range(1, days + 1)]
            future_ordinals = [d.toordinal() for d in future_dates]
            
            # Predict
            future_vals = p(future_ordinals)
            
            # Create DataFrame
            future_df = pd.DataFrame({
                'ds': future_dates,
                'yhat': future_vals,
                'yhat_lower': future_vals * 0.95, # Mock confidence interval
                'yhat_upper': future_vals * 1.05,
                'type': 'forecast'
            })
            
            # History inputs
            history_df = pd.DataFrame({
                'ds': data['ds'],
                'yhat': data['y'], # Act as "fitted" for simplicity in fallback
                'yhat_lower': data['y'],
                'yhat_upper': data['y'],
                'type': 'history'
            })
            
            return pd.concat([history_df, future_df], ignore_index=True)
            
        return pd.DataFrame()
        
    def detect_capacity_risk(self, forecast, capacity_threshold):
        """Flags dates where demand exceeds capacity."""
        if forecast.empty: return pd.DataFrame()
        
        risks = forecast[forecast['yhat'] > capacity_threshold].copy()
        risks['risk_level'] = 'High'
        return risks
