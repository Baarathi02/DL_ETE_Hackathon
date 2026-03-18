import streamlit as st

st.set_page_config(
    page_title="India Electricity Forecast",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("⚡ India Electricity Demand Forecaster")
st.markdown("""
Powered by a stacked LSTM model trained on
**Ember's India Monthly Electricity dataset**
covering 36 states from 2019 → 2025.
""")

c1, c2, c3, c4 = st.columns(4)
c1.metric("States",         "36")
c2.metric("Training period","2019 – 2025")
c3.metric("Forecast",       "3 months ahead")
c4.metric("Model",          "Stacked LSTM")

st.divider()
st.markdown("""
| Page | What it shows |
|---|---|
| Overview | Training metrics and dataset summary |
| Predict | Select any state — get a live 3-month forecast |
| Deficit / Surplus | Map of all states coloured by energy status |
| Transfer Routes | Suggested inter-state energy transfer routes |
""")