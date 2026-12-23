# QAForge — Unit, API and load tests in one readable test protocol (pytest, Locust, CI)

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="brand/logo-dark.png"><img src="brand/logo-light.png" alt="QAForge logo" height="72"></picture></p>

*[Français](README.fr.md)*

![QAForge — Screenshot](docs/screenshots/desktop-en.png)

**Live demo: https://yous-ai.github.io/qaforge/** (test, coverage and load-test reports in your browser)

Software testing project by **Youssouf SAOULI** (Bachelor Data & BI, Nexa / IA School). It demonstrates a complete test protocol on a small Python codebase:

| Level | What | Tool |
|---|---|---|
| Unit tests | `Assassin`, `Mage`, `Slayer`, `Demon` game classes (fixtures, parametrize, exceptions) | pytest |
| Integration tests | Characters fighting each other; regression test for a bug the integration test revealed (a dead character could still cast) | pytest |
| API / functional tests | CRUD on a Flask `/articles` REST API (status codes, validation, 404) | pytest + Flask test client |
| Coverage | Line coverage of `app/` | pytest-cov |
| Load test | 20 virtual users, weighted tasks: list 3, read one 1, create 1 (about 4 reads for 1 write) | Locust |
| CI/CD | Tests on every push, reports published to GitHub Pages | GitHub Actions |

## Quick start
- Windows: double-click `run.bat` · macOS/Linux: `./run.sh`
- Full beginner guide: [INSTALL.md](INSTALL.md)

## Project structure
```
app/game.py        domain model under test
app/api.py         Flask articles API (load-test target)
tests/             unit, integration and API tests
load/locustfile.py Locust scenario
scripts/build_reports.sh  generates docs/ reports
scripts/build_summary.py  reads those results into docs/summary.js (figures of the home page)
docs/              static site (GitHub Pages)
```

## Stack
Python 3.12 · pytest · pytest-cov · pytest-html · Flask · Locust · GitHub Actions · GitHub Pages

## Keywords
software testing, QA, test protocol, unit testing, integration testing, regression testing, API testing, load testing, performance testing, pytest, Locust, code coverage, CI/CD, GitHub Actions, Python, Youssouf SAOULI

## License
MIT – © 2026 Youssouf SAOULI
