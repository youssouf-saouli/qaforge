# QAForge — turn your Python tests into a report anyone can read

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/logo-dark.png"><img src="docs/brand/logo-light.png" alt="QAForge logo" height="72"></picture></p>

*[Français](README.fr.md)*

Copy this kit into a Python or Flask project and push. GitHub runs your pytest tests and publishes a web page saying, in English and French, **what was tested, what was expected and what your program really gave**.

**[Use this template](https://github.com/youssouf-saouli/qaforge/generate)** · **[See a real report](https://youssouf-saouli.github.io/qaforge/example/)** · [Website](https://youssouf-saouli.github.io/qaforge/)

![A QAForge report](docs/screenshots/report-en.png)

## Three steps
1. **Get the kit.** New project: press **Use this template**. Existing project: copy `qaforge/`, `qaforge.toml` and `.github/workflows/qaforge.yml` into it.
2. **Say where your code is** in `qaforge.toml` (not a web app? delete the `[load]` part):
   ```toml
   title   = "My project"
   project = "."
   code    = ["my_package"]
   tests   = "tests"
   install = "-r requirements.txt"
   ```
3. **Push.** Once, choose Settings > Pages > Source: **GitHub Actions**. Every push then updates `https://<you>.github.io/<repository>/`. If a test fails, GitHub shows a red cross and the page says what to fix.

On your computer (Python 3.11+): `python qaforge install`, then `python qaforge`, then open `report/index.html`. Details: [docs/INSTALL.md](docs/INSTALL.md).

## Who is it for?
- **Students and job seekers:** a link that shows the project works.
- **Teams and freelancers:** a client sees what works and what broke, without a terminal.
- **You, in three months:** the list of code no test ever ran.

## What the report contains
- Each test in plain words, with every check: expected, got, time, result.
- The lines of code your tests never ran.
- Optional: how your web app answers many simulated visitors.

**Clearer titles:** the first line of a test's docstring becomes its title; a line starting with `FR:` is the French title. Without a docstring, `test_empty_cart_is_free` becomes "Empty cart is free".

**The page is public.** It shows test values and error messages: never use real passwords or client data in tests. QAForge runs and explains your tests; it does not write them.

## What is in this repository
```
qaforge.toml        the only file to edit
qaforge/            the kit: runner, pytest plugin, report page
example/            a small Flask API and a game, with 25 tests: replace it with your project
docs/               website, guides, brand, the example's report
.github/workflows/  runs QAForge at each push (GitHub requires this folder)
```
Started from the template? Once your own report works, delete `example/` and `docs/`.

## Built with
Python · pytest · coverage.py · Locust · Flask (example) · GitHub Actions · GitHub Pages

By **Youssouf SAOULI**. It began as a software testing project at Nexa / IA School (Bachelor Data & BI).

## License
MIT – © 2026 Youssouf SAOULI
