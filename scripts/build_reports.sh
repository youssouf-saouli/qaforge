#!/usr/bin/env bash
# Generates docs/pytest-report.html, docs/coverage/, docs/locust-report.html
# and docs/summary.js, the figures shown on the home page.
set -e
cd "$(dirname "$0")/.."
rm -rf build docs/locust-report.html && mkdir build
pytest --html=docs/pytest-report.html --self-contained-html \
       --cov=app --cov-report=html:docs/coverage --cov-report=term \
       --cov-report=json:build/coverage.json --junitxml=build/junit.xml || true
python -m app.api > /tmp/api.log 2>&1 & PID=$!
sleep 2
locust -f load/locustfile.py --host=http://127.0.0.1:8000 --headless \
       -u 20 -r 5 -t 20s --html docs/locust-report.html || true
kill $PID
rm -f docs/coverage/.gitignore
python scripts/mobile_reports.py
python scripts/build_summary.py
