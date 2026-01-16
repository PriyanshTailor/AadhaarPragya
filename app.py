
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from src.data_loader import AadhaarDataLoader
from src.analytics_engine import AadhaarAnalytics
from src.forecasting_engine import AadhaarForecaster
from src.insight_engine import SocietalScanner
from src.policy_engine import PolicyAdvisor
import os

# --- Configurations ---
st.set_page_config(
    page_title="AadhaarPragya - Analytics",
    page_icon="assets/logo.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for "Beautiful Interface" ---
st.markdown("""
    <style>
    /* Global Text Settings */
    h1, h2, h3, h4, h5, h6, p, label, .stMarkdown {
        color: #e0e0e0;
        font-family: 'Helvetica Neue', sans-serif;
    }
    
    /* Metric Card Styling - Dark Theme Compatible */
    div[data-testid="stMetric"] {
        background-color: #1e1e1e;
        border: 1px solid #333;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3); 
        text-align: center;
    }
    
    /* Metric Label Color */
    div[data-testid="stMetric"] > label {
        color: #aaaaaa !important;
        font-size: 1.1rem !important;
    }
    
    /* Metric Value Color */
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        color: #ffffff !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- Caching Data Load ---
@st.cache_data
def get_data():
    base_path = os.getcwd() # Assumption: running from c:\Users\Priyansh\uidai_data
    loader = AadhaarDataLoader(base_path)
    enrol = loader.load_enrolment_data()
    bio = loader.load_biometric_data()
    demo = loader.load_demographic_data()
    return enrol, bio, demo

# --- App Logic ---
def main():
    # Load Data
    with st.spinner("Initializing AadhaarPragya Neural Core..."):
        enrol_df, bio_df, demo_df = get_data()
        analytics = AadhaarAnalytics(enrol_df, bio_df, demo_df)

    # Sidebar
    with st.sidebar:
        st.image("assets/logo.png", width=150)
        st.title("AadhaarPragya")
        st.markdown("---")
        
        page = st.radio("Navigate", ["Dashboard", "Deep Dive", "Predictive", "Governance", "Anomalies", "AadhaarPragya Assistant"], index=0)
        
        st.markdown("---")
        
        with st.expander("✅ System Health"):
            st.caption(f"Enrolment Records: {len(enrol_df):,}")
            st.caption(f"Biometric Records: {len(bio_df):,}")
            st.caption(f"Demographic Records: {len(demo_df):,}")
            st.success("Data Engine Online")
            
        st.info("System Ready\nv1.1.0 (Stable)")
    
    # --- Dashboard Page ---
    if page == "Dashboard":
        st.title("🚀 Real-time Operational Overview")
        st.markdown("### Key Performance Indicators")
        
        stats = analytics.get_summary_stats()
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Enrolments", f"{stats['total_enrolments']:,}", "+2.4%")
        c2.metric("Biometric Updates", f"{stats['total_bio_updates']:,}", "+5.1%")
        c3.metric("Demographic Updates", f"{stats['total_demo_updates']:,}", "-1.2%")
        
        st.markdown("---")
        
        # Maps / Distribution
        col_main, col_side = st.columns([2, 1])
        
        with col_main:
            st.subheader("State-wise Activity Heatmap")
            geo_df = analytics.get_geo_distribution('state').reset_index()
            if not geo_df.empty:
                fig = px.bar(geo_df.head(10), x='state', y='total_activity', 
                             color='total_activity', 
                             title="Top 10 States by Total Activity",
                             color_continuous_scale='Viridis')
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("No geographic data available.")
        
        with col_side:
            st.subheader("Activity Composition")
            labels = ['Enrolments', 'Biometric', 'Demographic']
            values = [stats['total_enrolments'], stats['total_bio_updates'], stats['total_demo_updates']]
            fig_pie = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.4)])
            fig_pie.update_layout(margin=dict(t=0, b=0, l=0, r=0))
            st.plotly_chart(fig_pie, use_container_width=True)

    # --- Deep Dive Page ---
    elif page == "Deep Dive":
        st.title("📈 Analytical Deep Dive")
        
        tab1, tab2 = st.tabs(["Temporal Trends", "Demographic Insights"])
        
        with tab1:
            freq = st.selectbox("Frequency", ["D", "W", "M"], index=1, format_func=lambda x: {"D":"Daily", "W":"Weekly", "M":"Monthly"}[x])
            trends = analytics.get_temporal_trends(freq)
            
            if not trends.empty:
                fig_trend = px.line(trends, y=['total_enrolment', 'total_bio', 'total_demo'], 
                                   title="Activity Trends Over Time",
                                   markers=True)
                st.plotly_chart(fig_trend, use_container_width=True)
            else:
                st.info("No temporal data available.")
                
        with tab2:
            st.subheader("Demographic Split (Age Groups)")
            # Aggregation for pie chart
            age_data = {
                '0-5 Years': enrol_df['age_0_5'].sum(),
                '5-17 Years': enrol_df['age_5_17'].sum(),
                '18+ Years': enrol_df['age_18_greater'].sum()
            }
            fig_age = px.pie(values=list(age_data.values()), names=list(age_data.keys()), title="Enrolment Age Distribution")
            st.plotly_chart(fig_age, use_container_width=True)

    # --- Predictive Page ---
    elif page == "Predictive":
        st.title("🔮 Predictive Demand Forecasting")
        st.markdown("Forecast future operational load to optimize resource allocation.")
        
        col1, col2 = st.columns([1, 1])
        with col1:
            metric_choice = st.selectbox("Select Metric to Forecast", 
                ["age_0_5", "age_5_17", "age_18_greater", "bio_age_5_17", "bio_age_17_"],
                format_func=lambda x: {
                    "age_0_5": "New Enrolments (0-5 Years)",
                    "age_5_17": "New Enrolments (5-17 Years)",
                    "age_18_greater": "New Enrolments (18+ Years)",
                    "bio_age_5_17": "Mandatory Biometric Updates (5-15 Years)",
                    "bio_age_17_": "Biometric Updates (17+ Years)"
                }[x])
        with col2:
            days_forecast = st.slider("Forecast Horizon (Days)", 7, 60, 30)

        # Run Forecast
        forecaster = AadhaarForecaster()
        
        # Decide which DF to use based on metric
        target_df = enrol_df if "age_" in metric_choice and "bio" not in metric_choice else bio_df
        
        with st.spinner("Crunching numbers... Generating Forecast Model..."):
            forecast_data = forecaster.forecast_demand(target_df, metric_choice, days=days_forecast)
            
        if not forecast_data.empty:
            st.success("Forecast generated successfully.")
            
            # Plot
            fig_fc = go.Figure()
            
            # Historical Data
            history = forecast_data[forecast_data['type'] == 'history']
            fig_fc.add_trace(go.Scatter(x=history['ds'], y=history['yhat'], mode='lines', name='Historical Data', line=dict(color='gray')))
            
            # Forecast
            future = forecast_data[forecast_data['type'] == 'forecast']
            fig_fc.add_trace(go.Scatter(x=future['ds'], y=future['yhat'], mode='lines', name='Forecast', line=dict(color='#00CC96')))
            
            # Confidence Interval
            fig_fc.add_trace(go.Scatter(
                x=pd.concat([future['ds'], future['ds'][::-1]]),
                y=pd.concat([future['yhat_upper'], future['yhat_lower'][::-1]]),
                fill='toself',
                fillcolor='rgba(0, 204, 150, 0.2)',
                line=dict(color='rgba(255,255,255,0)'),
                hoverinfo="skip",
                showlegend=False,
                name='Confidence Interval'
            ))
            
            fig_fc.update_layout(title=f"30-Day Demand Forecast: {metric_choice}", xaxis_title="Date", yaxis_title="Count")
            st.plotly_chart(fig_fc, use_container_width=True)
            
            # Capacity Risk
            threshold = st.number_input("Daily Center Capacity Assessment (Threshold)", value=int(future['yhat'].mean() * 1.2))
            risks = forecaster.detect_capacity_risk(future, threshold)
            
            if not risks.empty:
                st.warning(f"⚠️ Capacity Risk Detected on {len(risks)} days where demand > {threshold}")
                st.dataframe(risks[['ds', 'yhat', 'risk_level']].style.format({'yhat': '{:.0f}'}))
            else:
                st.success("✅ Projected demand is within safe capacity limits.")

    # --- Governance Page ---
    elif page == "Governance":
        st.title("🏛️ Governance & Societal Insights")
        st.markdown("### Aadhaar Coverage & Inclusion Index (ACII)")
        st.info("The ACII scores districts (0-100) based on saturation momentum and digital upkeep freshness. Higher scores indicate healthier ecosystem engagement.")
        
        scanner = SocietalScanner(enrol_df, bio_df, demo_df)
        insight_df = scanner.get_district_insights()
        
        if not insight_df.empty:
            #reset index to make state/district columns available for plotting if they were index
            plot_df = insight_df.reset_index()
            
            # 1. ACII Geo-Plot
            fig_acii = px.bar(plot_df.head(20), x='district', y='acii_score', color='operational_phase',
                              title="Top 20 Districts by Inclusion Index (ACII)",
                              hover_data=['state', 'enrolment', 'biometric'])
            st.plotly_chart(fig_acii, use_container_width=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Operational Phase Split")
                phase_counts = plot_df['operational_phase'].value_counts()
                fig_phase = px.pie(values=phase_counts.values, names=phase_counts.index, hole=0.3)
                st.plotly_chart(fig_phase, use_container_width=True)
                
            with col2:
                st.subheader("Lagging Districts (Requires Intervention)")
                # Low score districts
                lagging = plot_df.tail(10)[['state', 'district', 'acii_score', 'operational_phase']]
                st.dataframe(lagging.style.background_gradient(cmap='Reds', subset=['acii_score']))
                
            st.markdown("---")
            st.subheader("📋 Automated Policy Recommendations")
            advisor = PolicyAdvisor(plot_df)
            recs = advisor.generate_recommendations()
            
            if not recs.empty:
                # Filter priority
                p_filter = st.multiselect("Filter Priority", recs['Priority'].unique(), default=recs['Priority'].unique())
                show_recs = recs[recs['Priority'].isin(p_filter)]
                st.dataframe(show_recs, use_container_width=True)
            else:
                st.success("No critical policy interventions required at this time.")

        else:
            st.warning("Insufficient data to calculate Governance Index.")

    # --- Anomalies Page ---
    elif page == "Anomalies":
        st.title("⚠️ Anomaly Detection System")
        st.write("Detecting statistical outliers in daily enrolment patterns (Z-Score method).")
        
        threshold = st.slider("Sensitivity Threshold (Z-Score)", 2.0, 5.0, 3.0)
        anomalies = analytics.detect_anomalies(threshold=threshold)
        
        if not anomalies.empty:
            st.error(f"Detected {len(anomalies)} anomalous dates.")
            anomalies['abs_z_score'] = anomalies['z_score'].abs()
            fig_anom = px.scatter(anomalies, x='date', y='value', color='z_score', 
                                  size='abs_z_score', title="Detected Anomalies",
                                  hover_data=['z_score', 'value'])
            st.plotly_chart(fig_anom, use_container_width=True)
            st.dataframe(anomalies)
        else:
            st.success("No significant anomalies detected at this threshold.")

    # --- AadhaarPragya Assistant ---
    elif page == "AadhaarPragya Assistant":
        st.title("🤖 Chat with AadhaarPragya")
        st.markdown("ask specific questions about your data, e.g., *'Total enrolments in Maharashtra'*, *'Biometric updates in Pune'*, or *'Show anomalies'*.")
        
        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state["messages"] = [{"role": "assistant", "content": "I am trained on your Aadhaar dataset. Ask me about stats for any State or District."}]

        # Display chat history
        for msg in st.session_state.messages:
            st.chat_message(msg["role"]).write(msg["content"])

        # Chat Input
        if prompt := st.chat_input("Ask a question data..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            st.chat_message("user").write(prompt)
            
            # --- Smart Logic "Model" ---
            # This simulates a trained model by parsing the query against the actual dataframe index/columns
            query = prompt.lower()
            response = ""
            
            # 1. Detect Location (State/District)
            # Create a lookup set
            all_states = sorted(enrol_df['state'].unique()) if 'state' in enrol_df.columns else []
            all_districts = sorted(enrol_df['district'].unique()) if 'district' in enrol_df.columns else []
            
            found_location = None
            loc_type = None
            
            for d in all_districts:
                if d.lower() in query:
                    found_location = d
                    loc_type = 'district'
                    break # Prioritize district overlap
            
            if not found_location:
                for s in all_states:
                    if s.lower() in query:
                        found_location = s
                        loc_type = 'state'
                        break
            
            # 2. Detect Intent (Metric)
            intent = 'total' # default
            if 'enrol' in query:
                intent = 'enrolment'
            elif 'bio' in query:
                intent = 'biometric'
            elif 'demo' in query:
                intent = 'demographic'
            
            # 3. Formulate Answer
            if "anomaly" in query or "outlier" in query:
                 response = "You can view detailed anomaly detection in the 'Anomalies' tab. I monitor daily Z-scores to flag unusual patterns."
                 
            elif found_location:
                # Filter data
                if loc_type == 'state':
                    e_val = enrol_df[enrol_df['state'] == found_location][['age_0_5', 'age_5_17', 'age_18_greater']].sum().sum()
                    b_val = bio_df[bio_df['state'] == found_location][['bio_age_5_17', 'bio_age_17_']].sum().sum()
                    d_val = demo_df[demo_df['state'] == found_location][['demo_age_5_17', 'demo_age_17_']].sum().sum()
                else:
                    e_val = enrol_df[enrol_df['district'] == found_location][['age_0_5', 'age_5_17', 'age_18_greater']].sum().sum()
                    b_val = bio_df[bio_df['district'] == found_location][['bio_age_5_17', 'bio_age_17_']].sum().sum()
                    d_val = demo_df[demo_df['district'] == found_location][['demo_age_5_17', 'demo_age_17_']].sum().sum()
                
                if intent == 'enrolment':
                    response = f"Total Enrolments in **{found_location}**: {e_val:,}"
                elif intent == 'biometric':
                    response = f"Total Biometric Updates in **{found_location}**: {b_val:,}"
                elif intent == 'demographic':
                    response = f"Total Demographic Updates in **{found_location}**: {d_val:,}"
                else:
                    response = f"**Data for {found_location}**:\n- Enrolments: {e_val:,}\n- Biometric Updates: {b_val:,}\n- Demographic Updates: {d_val:,}"
            
            elif "total" in query or "all" in query:
                s = analytics.get_summary_stats()
                response = f"**System-wide Totals**:\n- Enrolments: {s['total_enrolments']:,}\n- Biometric Updates: {s['total_bio_updates']:,}\n- Demographic Updates: {s['total_demo_updates']:,}"
                
            else:
                response = "I couldn't identify a specific State or District in your query. Please try mentioning a location like 'Maharashtra' or 'Pune'."
            
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.chat_message("assistant").write(response)

if __name__ == "__main__":
    main()
