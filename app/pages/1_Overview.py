import streamlit as st
import pandas as pd
from components.model_loader import load_classify

st.set_page_config(page_title="Overview", layout="wide")
st.title("Overview")

clf       = load_classify()
status_df = clf['status_df']

# ── KPI row ───────────────────────────────────────────────────
d = len(status_df[status_df['status'] == 'DEFICIT'])
s = len(status_df[status_df['status'] == 'SURPLUS'])
b = len(status_df[status_df['status'] == 'BALANCED'])
total_gap = status_df['gap_gwh'].abs().sum()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Deficit states",  d)
c2.metric("Surplus states",  s)
c3.metric("Balanced states", b)
c4.metric("Total gap (GWh)", f"{total_gap:,.0f}")

st.divider()

# ── Full state table ──────────────────────────────────────────
st.subheader("All states — energy status")

def colour_status(val):
    colours = {
        'DEFICIT' : 'background-color:#4a1515;color:#f09595',
        'SURPLUS' : 'background-color:#1a3a12;color:#c0dd97',
        'BALANCED': 'background-color:#3a2e0a;color:#fac775',
    }
    return colours.get(val, '')

styled = (
    status_df[['state','status','demand_gwh',
               'supply_gwh','gap_gwh','gap_pct']]
    .rename(columns={
        'state'      : 'State',
        'status'     : 'Status',
        'demand_gwh' : 'Demand (GWh)',
        'supply_gwh' : 'Supply (GWh)',
        'gap_gwh'    : 'Gap (GWh)',
        'gap_pct'    : 'Gap %',
    })
    .style.applymap(colour_status, subset=['Status'])
    .format({'Demand (GWh)': '{:.1f}',
             'Supply (GWh)': '{:.1f}',
             'Gap (GWh)'   : '{:+.1f}',
             'Gap %'       : '{:+.2f}%'})
)
st.dataframe(styled, use_container_width=True, height=600)

st.divider()
st.subheader("Deficit / surplus analysis chart")
import os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
st.image(
    os.path.join(BASE, 'outputs', 'deficit_surplus_analysis.png'),
    use_column_width=True
)
