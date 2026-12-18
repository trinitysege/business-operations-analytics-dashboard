import pandas as pd
import pytest
from analytics import validate_data,calculate_kpis,team_scorecard,monthly_volume

def sample():
    return pd.DataFrame([
      {"ticket_id":"A1","created_at":"2025-01-02","team":"Support","priority":"High","status":"Closed","resolution_hours":4,"first_response_minutes":15,"sla_met":True,"csat":5},
      {"ticket_id":"A2","created_at":"2025-01-03","team":"Billing","priority":"Low","status":"Open","resolution_hours":None,"first_response_minutes":30,"sla_met":None,"csat":None},
      {"ticket_id":"A3","created_at":"2025-02-01","team":"Support","priority":"Medium","status":"Closed","resolution_hours":8,"first_response_minutes":20,"sla_met":False,"csat":3},
    ])

def test_valid_sample_passes():
    assert validate_data(sample())==[]

def test_duplicate_ticket_ids_are_rejected():
    df=sample(); df.loc[1,"ticket_id"]="A1"
    assert "ticket_id must be present and unique" in validate_data(df)

def test_kpis_use_closed_cases_for_resolution_rate_and_sla():
    k=calculate_kpis(sample())
    assert k["ticket_count"]==3 and k["resolved_count"]==2
    assert k["resolution_rate"]==pytest.approx(2/3)
    assert k["sla_compliance"]==pytest.approx(.5)
    assert k["avg_resolution_hours"]==6

def test_scorecard_groups_by_team():
    result=team_scorecard(sample())
    assert set(result.team)=={"Support","Billing"}
    assert result.iloc[0].team=="Support"

def test_monthly_volume_counts_created_tickets():
    result=monthly_volume(sample())
    assert result.ticket_count.tolist()==[2,1]
