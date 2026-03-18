import streamlit as st
from components.model_loader import load_classify
from components.map_builder  import build_status_fig

st.set_page_config(page_title="Deficit / Surplus", layout="wide")
st.title("State-wise Energy Status")

clf       = load_classify()
status_df = clf['status_df']

d = len(status_df[status_df['status'] == 'DEFICIT'])
s = len(status_df[status_df['status'] == 'SURPLUS'])
b = len(status_df[status_df['status'] == 'BALANCED'])

c1, c2, c3 = st.columns(3)
c1.metric("Deficit states",  d)
c2.metric("Surplus states",  s)
c3.metric("Balanced states", b)

st.divider()

col1, col2 = st.columns([3, 1])

with col1:
    fig = build_status_fig(status_df)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Status table")
    for status, emoji in [('DEFICIT','🔴'),('SURPLUS','🟢'),('BALANCED','🟡')]:
        grp = status_df[status_df['status'] == status]
        if grp.empty:
            continue
        st.markdown(f"**{emoji} {status}**")
        for _, r in grp.iterrows():
            st.markdown(
                f"- {r['state']}  `{r['gap_pct']:+.1f}%`"
            )
        st.markdown("")