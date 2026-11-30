# Customer Support & Customer Success — AI Workflow Review

A portfolio-ready Python project that reviews sample customer-support conversations and turns them into actionable workflow insights.

## Features
- Classifies incoming messages into support categories.
- Estimates customer sentiment with transparent keyword rules.
- Suggests ticket priority.
- Reviews draft agent replies for acknowledgement, next steps, expectations, and length.
- Recommends follow-up actions and exports a CSV report.

> Demo project using synthetic sample data and heuristic NLP. Not a production system; human review is required.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Structure
```text
app.py
src/workflow.py
data/sample_customer_queries.csv
reports/workflow_analysis.md
requirements.txt
```

## Responsible use
Use only approved, anonymised customer data. Do not use sentiment or priority scores as the sole basis for decisions.

## Author
Jannathul Firdows