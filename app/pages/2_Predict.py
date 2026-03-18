import streamlit as st
import plotly.graph_objects as go
from components.model_loader import load_preprocessed, predict_live

st.set_page_config(page_title="Predict", layout="wide")
st.title("Live Demand Forecast")

pre    = load_preprocessed()
states = sorted(pre['states'])

col1, col2 = st.columns([1, 2])

with col1:
    selected = st.selectbox("Select a state", states)
    run      = st.button("Run forecast ➤", type="primary")

if run:
    with st.spinner(f"Running LSTM for {selected}..."):
        pred = predict_live(selected, pre)

    if pred is None:
        st.error(f"No trained model found for {selected}.")
    else:
        with col1:
            st.success("Forecast ready")
            st.metric("Month + 1", f"{pred['month1']:,} GWh")
            st.metric("Month + 2", f"{pred['month2']:,} GWh")
            st.metric("Month + 3", f"{pred['month3']:,} GWh")

        with col2:
            pivot  = pre['pivot_df']
            hist   = pivot[selected].dropna().tail(24)

            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=list(range(len(hist))),
                y=hist.values.tolist(),
                mode='lines',
                name='Historical (24 months)',
                line=dict(color='#378ADD', width=2),
            ))
            fig.add_trace(go.Scatter(
                x=[len(hist)-1, len(hist), len(hist)+1, len(hist)+2],
                y=[hist.values[-1],
                   pred['month1'], pred['month2'], pred['month3']],
                mode='lines+markers',
                name='Forecast (3 months)',
                line=dict(color='#E24B4A', width=2, dash='dash'),
                marker=dict(size=9, color='#E24B4A'),
            ))
            fig.update_layout(
                title=f"{selected} — history + 3-month forecast",
                xaxis_title="Month index",
                yaxis_title="GWh",
                paper_bgcolor='#0d1117',
                plot_bgcolor='#0d1117',
                font=dict(color='white'),
                legend=dict(bgcolor='rgba(0,0,0,0)'),
                height=420,
                margin=dict(l=0, r=0, t=40, b=0),
            )
            st.plotly_chart(fig, use_container_width=True)