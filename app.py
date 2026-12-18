from __future__ import annotations
import pandas as pd
import streamlit as st
from analytics import validate_data, calculate_kpis, team_scorecard, monthly_volume

st.set_page_config(page_title="Business Operations Analytics",page_icon="📊",layout="wide")
st.title("Business Operations Analytics Dashboard")
st.caption("Filter a synthetic service dataset, inspect operating KPIs and export a team scorecard.")
uploaded=st.sidebar.file_uploader("Upload operations CSV",type=["csv"])
try:
    df=pd.read_csv(uploaded) if uploaded else pd.read_csv("data/support_operations.csv")
except Exception as exc:
    st.error(f"Could not load input: {exc}"); st.stop()
errors=validate_data(df)
if errors:
    for e in errors: st.error(e)
    st.stop()
df["created_at"]=pd.to_datetime(df["created_at"])
teams=sorted(df.team.dropna().unique())
priorities=sorted(df.priority.dropna().unique())
team_pick=st.sidebar.multiselect("Teams",teams,default=teams)
priority_pick=st.sidebar.multiselect("Priorities",priorities,default=priorities)
filtered=df[df.team.isin(team_pick)&df.priority.isin(priority_pick)].copy()
if filtered.empty: st.warning("No records match the selected filters."); st.stop()
k=calculate_kpis(filtered)
st.subheader("1. Key performance indicators")
c=st.columns(5)
c[0].metric("Tickets",f"{k['ticket_count']:,}")
c[1].metric("Resolution rate",f"{k['resolution_rate']:.1%}")
c[2].metric("SLA compliance",f"{k['sla_compliance']:.1%}")
c[3].metric("Avg. resolution",f"{k['avg_resolution_hours']:.1f} h")
c[4].metric("Avg. CSAT",f"{k['avg_csat']:.2f}/5")
left,right=st.columns(2)
with left:
    st.markdown("**Monthly ticket volume**")
    st.bar_chart(monthly_volume(filtered).set_index("month"))
with right:
    st.markdown("**Workload by team**")
    st.bar_chart(filtered.groupby("team").size().sort_values(ascending=False))
st.subheader("2. Team scorecard")
score=team_scorecard(filtered)
st.dataframe(score,use_container_width=True,hide_index=True)
st.download_button("Download team scorecard CSV",score.to_csv(index=False).encode(),"team_scorecard.csv","text/csv")
st.subheader("3. Ticket-level exploration")
st.dataframe(filtered.sort_values("created_at",ascending=False),use_container_width=True,hide_index=True)
st.download_button("Download filtered records CSV",filtered.to_csv(index=False).encode(),"filtered_operations.csv","text/csv")
st.caption("All records are synthetic. Compare teams with caution: workload mix, complexity, staffing and policy differences matter.")
