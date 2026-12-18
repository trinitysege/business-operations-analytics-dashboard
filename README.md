# Business Operations Analytics Dashboard


> **Portfolio directory:** [View the complete AI & Data Work Portfolio](https://github.com/trinitysege/python-data-annotation-validation-tool/blob/main/EMPLOYER_PORTFOLIO.md) for all 12 demonstrations, role mapping and live app links.

[![Python CI](https://github.com/trinitysege/business-operations-analytics-dashboard/actions/workflows/ci.yml/badge.svg)](https://github.com/trinitysege/business-operations-analytics-dashboard/actions/workflows/ci.yml)

An interactive operations-analytics project for exploring service workload, resolution performance, service-level compliance and customer satisfaction. It turns a ticket-level CSV into a filtered management dashboard and exportable team scorecard.

> **Data note:** the included 700-row dataset is synthetic and generated for demonstration. It is not a real employer/client dataset and must not be used as an external benchmark.


## Live demo

[Open the deployed Streamlit application](https://trinitysege-business-operations-analytics-dashboard-app-mr5sjz.streamlit.app/)

## Features

- CSV ingestion with basic schema, ID, date, priority and status validation.
- Inclusive date filters plus team and priority filters.
- KPI calculations for ticket volume, resolution rate, SLA compliance, average resolution time, first response and CSAT.
- Monthly workload trend and team workload chart.
- Team scorecard and ticket-level drill-down.
- CSV exports for the filtered records and team scorecard.
- Unit tests for KPI definitions, date filtering, scorecard aggregation and monthly trends.

## Visual previews

**Monthly volume**

![Monthly ticket volume](assets/monthly_volume_preview.svg)

**Team workload**

![Ticket workload by team](assets/team_workload_preview.svg)

The preview illustrations show the types of views available; the Streamlit app renders the interactive charts and builds a filtered team scorecard at runtime. Rebuild the dataset with `python scripts/generate_sample_data.py`.

## Run locally

```bash
git clone https://github.com/trinitysege/business-operations-analytics-dashboard.git
cd business-operations-analytics-dashboard
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens with `data/support_operations.csv`. To use another file, upload a CSV with the fields listed below.

## Data dictionary

| Field | Meaning |
|---|---|
| `ticket_id` | Unique synthetic service-ticket identifier |
| `created_at` | Ticket creation timestamp |
| `team`, `channel` | Operating team and intake channel |
| `priority` | Urgent, High, Medium or Low |
| `status` | Open or Closed |
| `customer_segment` | Standard, Business or Enterprise |
| `resolution_hours` | Elapsed hours to resolution; blank for open records |
| `first_response_minutes` | Minutes to first response |
| `sla_met` | True/False for resolved cases; blank for open cases |
| `csat` | Synthetic customer-satisfaction score, 1–5; may be blank |

## Example dashboard results (synthetic sample)

The included 700-row dataset is synthetic. The app calculates the resolution rate, SLA compliance, average resolution time, first-response time and CSAT from the selected filter view. The displayed measures are derived from the bundled CSV, not actual business results.

## Metric definitions

- **Resolution rate:** closed records divided by all records in the current filter view.
- **SLA compliance:** percentage of resolved records with `sla_met = True`; open cases are excluded from this denominator.
- **Average resolution:** arithmetic mean of recorded resolution hours for closed records.
- **Average CSAT:** mean of non-missing scores among closed records.
- **Monthly volume:** count of records by calendar month of `created_at`.

These are descriptive measures. A team-level comparison should account for case mix, work complexity, staffing and incoming volume before drawing performance conclusions. Correlation in this dataset does not establish causation.

## Tests and CI

```bash
python -m pytest -q
```

GitHub Actions runs the automated tests on pushes, pull requests and manual dispatch. The CI badge above becomes active when the repository is published and the workflow has run.

## Practical role simulation

**Scenario:** an operations analyst receives a monthly service export and is asked to report how the queue is changing, whether resolved work meets SLA targets, and where workload is concentrated. The analyst validates the file, narrows the reporting period, compares teams and priorities, investigates ticket-level exceptions, and exports the scorecard for a team review.

## What the result demonstrates

The application provides a repeatable path from a raw operational CSV to a set of documented KPIs, workload views and reusable exports. It demonstrates data cleaning, aggregation, exploratory analysis, KPI interpretation and dashboard communication—not a production warehouse or a live BI integration.

## Limitations and extensions

The sample is synthetic, static and intentionally small enough for an interactive demo. A production deployment would need a governed source, refresh schedule, access controls, data-quality monitoring, historical definitions for SLA policy changes, and a validated semantic layer.
