#!/usr/bin/env bash
# One command: create venv, install, run tests, build reports, open them.
set -e
cd "$(dirname "$0")"
python3 -m venv .venv
. .venv/bin/activate
pip install -q -r requirements.txt
bash scripts/build_reports.sh
echo "Reports ready: docs/index.html"
(command -v xdg-open >/dev/null && xdg-open docs/index.html) || (command -v open >/dev/null && open docs/index.html) || true
