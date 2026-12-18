# Retail Mini ETL

Beginner-friendly Python ETL pipeline that generates synthetic retail orders, cleans dirty data, computes KPIs, stores results in SQLite, and verifies logic with pytest.

## Tech Stack
- Python, Pandas, SQLite, Pytest

## Quick Start (2 Minutes)
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python src/etl.py
    python -m pytest -q

## One-Command Runner (Makefile)
- make run — runs python src/etl.py
- make test — runs python -m pytest -q
- make all — installs dependencies, runs ETL, and executes tests

## Security Defaults
- Raw/processed CSVs and local SQLite .db files are excluded via .gitignore.
- No real customer data or PII is committed.
