# app.py - FINAL CORRECTED VERSION
import streamlit as st
import plotly.express as px
from backend import get_smarter_mock_prediction, get_live_solar_wind_data, run_mock_simulation
import time
from datetime import datetime
import pandas as pd
import os

st.set_page_config(page_title="HeliosGuard Mission Control", page_icon="🛰️", layout="wide")

# --- Initialize Session State for Event Log ---
if 'event_log' not in st.session_state:
    st.session_state['event_log'] = [f"{datetime.now().strftime('%H:%M:%S')} UTC: System Initialized. Monitoring live data."]
if 'last_status' not in st.session_state:
    st.session_state['last_status'] = "Nominal"

# --- Sidebar ---
st.sidebar.title("HeliosGuard Controls")

with st.sidebar.expander("ℹ️ About This Project"):
    st.info("""
        **HeliosGuard** is a prototype of an AI-powered dashboard designed to predict and simulate the impact of space weather on missions. 
        
        - **Live Data:** Reacts to a real-time data feed from NOAA.
        - **Demo Mode:** Check the box below to see a simulated event cycle.
    """)

view_selection = st.sidebar.radio(
    "Select View:",
    ("🔴 Live Dashboard", "📜 Historical Analysis"),
    key="view_selector"
)
st.sidebar.markdown("---")
demo_mode = st.sidebar.checkbox("🚀 Enable Demo Mode")

# --- Main App Logic ---
st.title("🛰️ HeliosGuard Mission Control")

if view_selection == "🔴 Live Dashboard":
    st.markdown(f"**Timestamp:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC")

    live_data = get_live_solar_wind_data()
    prediction = get_smarter_mock_prediction(live_data, demo_mode=demo_mode)
    
    current_status = prediction['status']
    if current_status != st.session_state['last_status']:
        log_entry = f"{datetime.now().strftime('%H:%M:%S')} UTC: System status changed to **{current_status}**."
        st.session_state['event_log'].insert(0, log_entry)
        st.session_state['last_status'] = current_status

    if prediction['status'] == "Warning":
        st.error(f"**CRITICAL ALERT:** {prediction['summary']}. Protective action is advised.", icon="🚨")

    st.markdown("### Key Mission Metrics")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div style="background-color:{prediction['color']}; padding:10px; border-radius:10px; text-align:center;">
            <h4 style="color:white;">System Status</h4><h3 style="color:white;">{prediction['status']}</h3>
        </div>""", unsafe_allow_html=True)
    col2.metric("Mission Impact Score (MIS)", f"{prediction['mis_score']}/10")
    col3.metric("Live Solar Wind Speed", live_data["speed"])
    col4.metric("Live Proton Density", live_data["density"])

    st.info(f"**System Summary:** {prediction['summary']}")
    st.markdown("---")

    main_col, side_col = st.columns([3, 1])
    with main_col:
        st.subheader("Flare Probability Forecast (Next 48 Hours)")
        fig = px.line(prediction['forecast_df'], y='Probability', labels={'Timestamp': 'Time (UTC)'}, template="plotly_dark")
        fig.update_traces(line_color=prediction['color'], fill='tozeroy')
        st.plotly_chart(fig, use_container_width=True)

    with side_col:
        st.subheader("🔬 Impact Simulation")
        mission_choice = st.text_input("Enter Custom Mission/Asset Name:", "Crew Dragon Endurance")
        shielding_level = st.slider("Spacecraft Shielding (mm)", 1, 20, 10)

        # The simulation now runs automatically
        # every time a widget changes (like moving the slider).
        with st.spinner("Calculating..."):
            sim_results = run_mock_simulation(mission_choice, shielding_level, prediction['status'])

        # The results are displayed directly
        st.markdown(f"**{sim_results['header']}**")
        for key, value in sim_results.items():
            if key != 'header':
                st.write(f"**{key}:** {value}")
                
    with st.expander("Show Live Event Log"):
        for entry in st.session_state['event_log']:
            st.markdown(entry)
    
    time.sleep(2)
    st.rerun()

elif view_selection == "📜 Historical Analysis":
    st.header("Historical Event Analysis")
    st.info("Analyze the forecast data from a significant past solar event.")
    try:
        hist_df = pd.read_csv("historical_event.csv", parse_dates=['Timestamp']).set_index('Timestamp')
        st.write("### Flare Event: September 15, 2025")
        fig_hist = px.line(hist_df, y='Probability', title="Flare Probability Curve", labels={'Timestamp': 'Time (UTC)'}, template="plotly_dark")
        fig_hist.update_traces(line_color="purple", fill='tozeroy')
        st.plotly_chart(fig_hist, use_container_width=True)
        st.dataframe(hist_df)
    except Exception as e:
        st.error(f"Could not load historical data. Error: {e}")
        st.warning("Please ensure `historical_event.csv` exists in the same folder as `app.py`.")