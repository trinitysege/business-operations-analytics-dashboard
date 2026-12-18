"""KPI and aggregation functions for a synthetic support-operations dataset."""
import pandas as pd

REQUIRED={"ticket_id","created_at","team","priority","status","resolution_hours","first_response_minutes","sla_met","csat"}

def validate_data(df:pd.DataFrame)->list[str]:
    missing=sorted(REQUIRED-set(df.columns))
    if missing:return [f"Missing required columns: {', '.join(missing)}"]
    errors=[]
    if df.ticket_id.isna().any() or df.ticket_id.duplicated().any():errors.append("ticket_id must be present and unique")
    if pd.to_datetime(df.created_at,errors="coerce").isna().any():errors.append("created_at must contain valid dates")
    if not set(df.status.dropna().astype(str).str.lower()).issubset({"open","closed"}):errors.append("status must be Open or Closed")
    if not set(df.priority.dropna()).issubset({"Urgent","High","Medium","Low"}):errors.append("priority contains an unsupported value")
    return errors

def calculate_kpis(df:pd.DataFrame)->dict:
    closed=df[df.status.astype(str).str.lower()=="closed"]
    sla=pd.to_numeric(closed.sla_met,errors="coerce").dropna()
    resolution=pd.to_numeric(closed.resolution_hours,errors="coerce").dropna()
    csat=pd.to_numeric(closed.csat,errors="coerce").dropna()
    response=pd.to_numeric(df.first_response_minutes,errors="coerce").dropna()
    return {"ticket_count":int(len(df)),"resolved_count":int(len(closed)),
        "resolution_rate":float(len(closed)/len(df)) if len(df) else 0.0,
        "sla_compliance":float(sla.mean()) if len(sla) else 0.0,
        "avg_resolution_hours":float(resolution.mean()) if len(resolution) else 0.0,
        "avg_first_response_minutes":float(response.mean()) if len(response) else 0.0,
        "avg_csat":float(csat.mean()) if len(csat) else 0.0}

def team_scorecard(df:pd.DataFrame)->pd.DataFrame:
    rows=[]
    for team,g in df.groupby("team"):
        k=calculate_kpis(g)
        rows.append({"team":team,**k})
    return pd.DataFrame(rows).sort_values("ticket_count",ascending=False).reset_index(drop=True)

def monthly_volume(df:pd.DataFrame)->pd.DataFrame:
    dates=pd.to_datetime(df.created_at)
    return dates.dt.to_period("M").value_counts().sort_index().rename_axis("month").reset_index(name="ticket_count").assign(month=lambda x:x.month.astype(str))
