"""QAForge: run a project's tests and write one readable report.

    python qaforge install     install the test tools and the project's own needs
    python qaforge             run everything, write report/index.html
    python qaforge --output X  write X/index.html instead

Settings: qaforge.toml, next to this folder. Exit code 1 if something failed, so GitHub shows a red cross.
Author: Youssouf SAOULI - MIT licence
"""
import json
import os
import pathlib
import re
import shlex
import signal
import socket
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from urllib.parse import urlsplit

if sys.version_info < (3, 11):
    sys.exit("QAForge needs Python 3.11 or newer.")
import tomllib

KIT = pathlib.Path(__file__).resolve().parent
ROOT = KIT.parent
TOOLS = ["pytest>=8", "pytest-cov>=5"]
LOAD_TOOLS = ["locust>=2.20"]


def read_config():
    file = ROOT / "qaforge.toml"
    if not file.exists():
        sys.exit(f"Missing file: {file}")
    try:
        config = tomllib.loads(file.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as error:
        sys.exit(f"qaforge.toml cannot be read: {error}")
    missing = [key for key in ("title", "project", "code", "tests") if key not in config]
    missing += [f"load.{key}" for key in ("start", "url", "file", "users", "seconds") if "load" in config and key not in config["load"]]
    if missing:
        sys.exit("Missing in qaforge.toml: " + ", ".join(missing))
    config["folder"] = ROOT / config["project"]
    paths = [config["tests"], *config["code"]] + ([config["load"]["file"]] if "load" in config else [])
    for path in paths:
        if not (config["folder"] / path).exists():
            sys.exit(f"qaforge.toml names a path that does not exist: {config['folder'] / path}")
    return config


def install(config):
    pip = [sys.executable, "-m", "pip", "install"]
    subprocess.run(pip + TOOLS + (LOAD_TOOLS if "load" in config else []), check=True)
    if config.get("install"):
        subprocess.run(pip + shlex.split(config["install"]), cwd=config["folder"], check=True)


def run_tests(config, tmp):
    """pytest does the testing; qaforge_recorder.py, loaded as a plugin, writes down what happened."""
    env = os.environ | {
        "QAFORGE_RESULTS": str(tmp / "tests.json"),
        "PYTHONPATH": os.pathsep.join(filter(None, [str(KIT), os.environ.get("PYTHONPATH")])),
        "COVERAGE_FILE": str(tmp / "coverage"),
    }
    command = [sys.executable, "-m", "pytest", config["tests"], "-p", "qaforge_recorder", "-o", "enable_assertion_pass_hook=true",
               "--tb=short", f"--cov-report=json:{tmp / 'coverage.json'}", "--cov-report=term"]
    command += [f"--cov={folder}" for folder in config["code"]]
    code = subprocess.run(command, cwd=config["folder"], env=env).returncode
    if not (tmp / "tests.json").exists():
        sys.exit("pytest stopped before running the tests: read its message above. Tools missing? Run: python qaforge install")
    return json.loads((tmp / "tests.json").read_text(encoding="utf-8")), code


def read_coverage(config, tmp):
    file = tmp / "coverage.json"
    if not file.exists():
        return None
    data = json.loads(file.read_text(encoding="utf-8"))
    files = []
    for name, part in sorted(data["files"].items()):
        total = part["summary"]["num_statements"]
        if not total:
            continue
        lines = (config["folder"] / name).read_text(encoding="utf-8").splitlines()
        files.append({"file": name.replace("\\", "/"), "total": total, "covered": part["summary"]["covered_lines"],
                      "missed": [[n, lines[n - 1].strip()] for n in part["missing_lines"][:30]]})
    totals = data["totals"]
    return {"files": files, "total": totals["num_statements"], "covered": totals["covered_lines"]} if files else None


def answers(url):
    """True if a program listens at this address."""
    address = urlsplit(url)
    with socket.socket() as s:
        s.settimeout(1)
        return s.connect_ex((address.hostname, address.port or 80)) == 0


def stop(process):
    """Stops the app and the processes it started."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/t", "/f", "/pid", str(process.pid)], capture_output=True)
    else:
        os.killpg(process.pid, signal.SIGTERM)
    process.wait(timeout=10)


def run_load(load, folder, tmp):
    if answers(load["url"]):
        sys.exit(f"{load['url']} is already used by another program: close it, or we would test the wrong one.")
    command = shlex.split(load["start"])
    if command[0] in ("python", "python3"):
        command[0] = sys.executable
    app = subprocess.Popen(command, cwd=folder, start_new_session=os.name != "nt", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(60):
            if app.poll() is not None or answers(load["url"]):
                break
            time.sleep(0.5)
        if app.poll() is not None or not answers(load["url"]):
            sys.exit(f"The app did not start. Try this command yourself in {folder}: {load['start']}")
        page = tmp / "locust.html"
        subprocess.run([sys.executable, "-m", "locust", "-f", load["file"], f"--host={load['url']}", "--headless", "--only-summary",
                        "-u", str(load["users"]), "-r", str(max(1, load["users"] // 4)), "-t", f"{load['seconds']}s", "--html", str(page)], cwd=folder)
    finally:
        if app.poll() is None:
            stop(app)
    # Locust's own page carries its figures as JSON: read them there.
    html = page.read_text(encoding="utf-8")
    data, _ = json.JSONDecoder().raw_decode(html[re.search(r"templateArgs\s*=\s*", html).end():])
    rows = [{"name": f"{r['method']} {r['name']}".strip(), "requests": r["num_requests"], "failures": r["num_failures"],
             "avg": round(r["avg_response_time"]), "p95": round(r.get("response_time_percentile_0.95") or 0),
             "max": round(r["max_response_time"])} for r in data["requests_statistics"]]
    return {"users": load["users"], "seconds": load["seconds"], "rows": rows[:-1], "total": rows[-1]}


def write_report(data, output):
    output.mkdir(parents=True, exist_ok=True)
    if output == ROOT / "report":
        (output / ".gitignore").write_text("*\n")  # a generated folder: Git must not save it
    text = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")  # no text of a test can close the <script>
    page = (KIT / "report.html").read_text(encoding="utf-8").replace('"@@DATA@@"', text)
    (output / "index.html").write_text(page, encoding="utf-8")


def main(args):
    config = read_config()
    if args == ["install"]:
        return install(config)
    if args and (args[0] != "--output" or len(args) != 2):
        sys.exit(__doc__)
    output = (ROOT / (args[1] if args else "report")).resolve()
    with tempfile.TemporaryDirectory() as folder:
        tmp = pathlib.Path(folder)
        # Fresh cache, outside the project: pytest must prepare the asserts for the recorder, and nothing is left behind.
        os.environ["PYTHONPYCACHEPREFIX"] = str(tmp / "cache")
        tests, code = run_tests(config, tmp)
        coverage = read_coverage(config, tmp)
        load = run_load(config["load"], config["folder"], tmp) if "load" in config else None
    server, repo = os.environ.get("GITHUB_SERVER_URL"), os.environ.get("GITHUB_REPOSITORY")
    write_report({"title": config["title"], "title_fr": config.get("title_fr"), "date": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                  "source": f"{server}/{repo}" if server and repo else None,
                  "tests": tests, "coverage": coverage, "load": load}, output)
    failed = code != 0 or bool(load and (load["total"]["failures"] or not load["total"]["requests"]))
    print(f"\n{'FAILED' if failed else 'PASSED'} - report: {output / 'index.html'}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
