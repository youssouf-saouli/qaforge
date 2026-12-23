# Install and run (beginner guide)

*[Français](INSTALL.fr.md)*

You do not need to install anything to **see** the results: open the live demo (link in the README).

To run everything yourself:

1. Install **Python 3.10 or newer** from https://www.python.org/downloads/ (on Windows tick "Add Python to PATH").
2. Download the project: green **Code** button on GitHub -> **Download ZIP**, then unzip it (or `git clone https://github.com/yous-ai/qaforge`).
3. Launch:
   - **Windows**: double-click `run.bat`.
   - **macOS / Linux**: open a terminal in the folder and type `./run.sh`.
4. The script creates a virtual environment, installs the dependencies, runs the tests, runs a 20-second load test and opens `docs/index.html` with the reports.

## Manual commands
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v                                           # tests only
python -m app.api                                   # API on http://127.0.0.1:8000
locust -f load/locustfile.py --host=http://127.0.0.1:8000   # Locust UI on http://localhost:8089
```

## Troubleshooting
- `python is not recognized`: reinstall Python and tick "Add Python to PATH".
- Port 8000 already used: close the other program or change the port in `app/api.py` and the commands.
