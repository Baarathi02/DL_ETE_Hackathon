import plotly.graph_objects as go

COLOR_MAP = {
    'DEFICIT' : '#E24B4A',
    'SURPLUS' : '#639922',
    'BALANCED': '#EF9F27',
}

STATE_COORDS = {
    'Andhra Pradesh'        : (15.9129,  79.7400),
    'Arunachal Pradesh'     : (28.2180,  94.7278),
    'Assam'                 : (26.2006,  92.9376),
    'Bihar'                 : (25.0961,  85.3131),
    'Chandigarh'            : (30.7333,  76.7794),
    'Chhattisgarh'          : (21.2787,  81.8661),
    'Dadra and Nagar Haveli and Daman and Diu': (20.1809, 73.0169),
    'Delhi'                 : (28.7041,  77.1025),
    'Goa'                   : (15.2993,  74.1240),
    'Gujarat'               : (22.2587,  71.1924),
    'Haryana'               : (29.0588,  76.0856),
    'Himachal Pradesh'      : (31.1048,  77.1734),
    'Jammu and Kashmir'     : (33.7782,  76.5762),
    'Jharkhand'             : (23.6102,  85.2799),
    'Karnataka'             : (15.3173,  75.7139),
    'Kerala'                : ( 8.5241,  76.9366),
    'Ladakh'                : (34.1526,  77.5770),
    'Lakshadweep'           : (10.5667,  72.6417),
    'Madhya Pradesh'        : (22.9734,  78.6569),
    'Maharashtra'           : (19.7515,  75.7139),
    'Manipur'               : (24.6637,  93.9063),
    'Meghalaya'             : (25.4670,  91.3662),
    'Mizoram'               : (23.1645,  92.9376),
    'Nagaland'              : (26.1584,  94.5624),
    'Odisha'                : (20.9517,  85.0985),
    'Puducherry'            : (11.9416,  79.8083),
    'Punjab'                : (31.1471,  75.3412),
    'Rajasthan'             : (27.0238,  74.2179),
    'Sikkim'                : (27.5330,  88.5122),
    'Tamil Nadu'            : (11.1271,  78.6569),
    'Telangana'             : (18.1124,  79.0193),
    'Tripura'               : (23.9408,  91.9882),
    'Uttar Pradesh'         : (26.8467,  80.9462),
    'Uttarakhand'           : (30.0668,  79.0193),
    'West Bengal'           : (22.9868,  87.8550),
}

GEO_STYLE = dict(
    scope='asia',
    center=dict(lat=22, lon=82),
    projection_scale=4.5,
    showland=True,    landcolor='#1e1e2e',
    showocean=True,   oceancolor='#0d1117',
    showcountries=True, countrycolor='#444',
    showcoastlines=True, coastlinecolor='#555',
    bgcolor='#0d1117',
)

LAYOUT_BASE = dict(
    paper_bgcolor='#0d1117',
    plot_bgcolor='#0d1117',
    font=dict(color='white'),
    margin=dict(l=0, r=0, t=50, b=0),
    height=600,
    legend=dict(
        bgcolor='rgba(30,30,46,0.8)',
        bordercolor='#444',
        borderwidth=1,
    ),
)

def build_status_fig(status_df):
    df = status_df.copy()
    df['lat'] = df['state'].map(lambda s: STATE_COORDS.get(s, (None,None))[0])
    df['lon'] = df['state'].map(lambda s: STATE_COORDS.get(s, (None,None))[1])
    df = df.dropna(subset=['lat','lon'])

    fig = go.Figure()
    for status, grp in df.groupby('status'):
        fig.add_trace(go.Scattergeo(
            lat=grp['lat'], lon=grp['lon'],
            mode='markers+text',
            name=status,
            marker=dict(size=14, color=COLOR_MAP[status],
                        line=dict(width=1, color='white'), opacity=0.9),
            text=grp['state'],
            textposition='top center',
            textfont=dict(size=8, color='white'),
            customdata=grp[['demand_gwh','supply_gwh',
                             'gap_gwh','gap_pct']].values,
            hovertemplate=(
                "<b>%{text}</b><br>"
                "Status : " + status + "<br>"
                "Demand : %{customdata[0]:.1f} GWh<br>"
                "Supply : %{customdata[1]:.1f} GWh<br>"
                "Gap    : %{customdata[2]:+.1f} GWh  "
                "(%{customdata[3]:+.2f}%%)"
                "<extra></extra>"
            ),
        ))
    fig.update_layout(
        title=dict(text='India — Predicted Energy Status', x=0.5,
                   font=dict(size=18)),
        geo=GEO_STYLE, **LAYOUT_BASE
    )
    return fig

def build_routes_fig(status_df, routes_df):
    fig = build_status_fig(status_df)
    for _, row in routes_df.iterrows():
        src = STATE_COORDS.get(row['from_state'])
        dst = STATE_COORDS.get(row['to_state'])
        if not src or not dst:
            continue
        fig.add_trace(go.Scattergeo(
            lat=[src[0], dst[0]], lon=[src[1], dst[1]],
            mode='lines',
            line=dict(width=2.5, color='#378ADD'),
            opacity=0.75, showlegend=False, hoverinfo='skip',
        ))
        mid = ((src[0]+dst[0])/2, (src[1]+dst[1])/2)
        fig.add_trace(go.Scattergeo(
            lat=[mid[0]], lon=[mid[1]],
            mode='markers+text',
            marker=dict(size=7, color='#378ADD', opacity=0.7),
            text=[f"{row['transfer_gwh']} GWh"],
            textposition='top center',
            textfont=dict(size=8, color='#85B7EB'),
            showlegend=False,
            hovertemplate=(
                f"<b>{row['from_state']} → {row['to_state']}</b><br>"
                f"Transfer : {row['transfer_gwh']} GWh<br>"
                f"Surplus  : {row['from_surplus']:+.2f}%<br>"
                f"Deficit  : {row['to_deficit']:+.2f}%"
                "<extra></extra>"
            ),
        ))
    fig.update_layout(
        title=dict(text='India — Suggested Energy Transfer Routes',
                   x=0.5, font=dict(size=18))
    )
    return fig