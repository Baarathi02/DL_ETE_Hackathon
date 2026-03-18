import streamlit as st
from components.model_loader import load_classify
from components.map_builder  import build_routes_fig

st.set_page_config(page_title="Transfer Routes", layout="wide")
st.title("Suggested Energy Transfer Routes")

clf       = load_classify()
status_df = clf['status_df']
routes_df = clf['routes_df']

col1, col2 = st.columns([3, 1])

with col1:
    fig = build_routes_fig(status_df, routes_df)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Route details")
    if routes_df.empty:
        st.info("No transfer routes found.")
    else:
        for _, r in routes_df.iterrows():
            st.markdown(
                f"🟢 **{r['from_state']}**  \n"
                f"→ 🔴 **{r['to_state']}**  \n"
                f"Transfer: `{r['transfer_gwh']} GWh`  \n"
                f"Surplus: `{r['from_surplus']:+.2f}%` → "
                f"Deficit: `{r['to_deficit']:+.2f}%`"
            )
            st.divider()