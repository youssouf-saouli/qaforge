# Install and use QAForge

*[Français](INSTALL.fr.md)*

Just looking? Open the [example report](https://youssouf-saouli.github.io/qaforge/example/): nothing to install.

## Run the example on your computer
You need Python 3.11 or newer (https://www.python.org/downloads/). In a terminal, inside the project folder:
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python qaforge install
python qaforge
```
Then open `report/index.html`. The example also runs a 20-second load test.

## Put it in your own project
1. Copy `qaforge/`, `qaforge.toml` and `.github/workflows/qaforge.yml` into your project.
2. Edit `qaforge.toml`:

| Setting | Meaning |
|---|---|
| `title`, `title_fr` | Title of the report; the French one is optional |
| `project` | Folder of your project, `"."` for this one |
| `code` | Folders whose coverage is measured |
| `tests` | Folder of your pytest tests |
| `install` | What pip installs for you: `"-r requirements.txt"`, `"-e ."`, or `""` |
| `[load]` | Load test with [Locust](https://docs.locust.io). Delete the section if you don't want it |

3. Run the two commands above to check.
4. On GitHub: Settings > Pages > Source: **GitHub Actions**. Then push.

The page is published from the main branch only. It is published even when a test fails, so readers see the true state; the run is then marked with a red cross.

## Troubleshooting
- `No module named pytest`: run `python qaforge install`.
- `is already used by another program`: something else listens at the address in `[load]`. Close it or change the port.
- `The app did not start`: try the `start` command yourself in the project folder.
- The `publish` job fails on GitHub: Pages is not set to **GitHub Actions**, or the repository is private on a free plan.
