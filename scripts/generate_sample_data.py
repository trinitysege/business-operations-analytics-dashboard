"""Regenerate the deterministic 700-row synthetic service operations dataset."""
import csv
from datetime import date, timedelta
from pathlib import Path

TEAMS=["Customer Care","Platform Support","Payments","Security & Trust"]
CHANNELS=["Email","Chat","Phone","Web form"]
PRIORITIES=["Low","Medium","High","Urgent"]
SEGMENTS=["Standard","Business","Enterprise"]

def main():
    rows=[]
    start=date(2025,1,1)
    for i in range(1,701):
        created=start+timedelta(days=(i*7)%365)
        closed=i%5!=0
        rows.append({
          "ticket_id":f"T-{i:05d}","created_at":created.isoformat(),
          "team":TEAMS[(i*7)%4],"channel":CHANNELS[(i*3)%4],
          "priority":PRIORITIES[(i*3)%4],"status":"Closed" if closed else "Open",
          "customer_segment":SEGMENTS[(i*5)%3],
          "resolution_hours":((i*13)%60+1) if closed else "",
          "first_response_minutes":(i*11)%180+5,
          "sla_met":(i%4!=0) if closed else "",
          "csat":(i*7)%5+1 if closed else ""
        })
    out=Path(__file__).resolve().parents[1]/"data"/"support_operations.csv"
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open("w",newline="",encoding="utf-8") as handle:
        writer=csv.DictWriter(handle,fieldnames=rows[0].keys())
        writer.writeheader();writer.writerows(rows)
    print(f"Wrote {len(rows)} synthetic records to {out}")

if __name__=="__main__": main()
