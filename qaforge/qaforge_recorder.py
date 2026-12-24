"""pytest plugin: writes down, for each test, its plain title, every check (expected / got), its time and its result.

pytest calls the functions named pytest_... at the right moment; they are called "hooks".
"""
import ast
import inspect
import json
import os
import re
import textwrap

import pytest

MAX_CHECKS, MAX_TEXT = 20, 200
tests, modules, collect_errors = {}, {}, []


def shorten(text):
    text = re.sub(r" at 0x[0-9a-fA-F]+", "", str(text))  # memory addresses help nobody
    return text if len(text) <= MAX_TEXT else text[:MAX_TEXT] + "…"


def titles(doc, name):
    """First line of the docstring, else the function name in words. A line starting with "FR:" is the French title."""
    lines = [line.strip() for line in (doc or "").splitlines() if line.strip()]
    french = next((line[3:].strip() for line in lines if line.startswith("FR:")), None)
    english = next((line for line in lines if not line.startswith("FR:")), None)
    english = english or re.sub(r"^test_?", "", name).replace("_", " ").strip().capitalize() or name
    return {"en": english, "fr": french or english}


def split_check(source, result, ok):
    """'hero.hp == 70' with result '130 == 70' becomes check hero.hp, expected 70, got 130."""
    try:
        tree = ast.parse(source.strip(), mode="eval").body
    except SyntaxError:
        tree = None
    if isinstance(tree, ast.Compare) and len(tree.ops) == 1 and isinstance(tree.ops[0], ast.Eq) and result.count(" == ") == 1:
        got, expected = result.split(" == ")
        return {"check": shorten(ast.unparse(tree.left)), "expected": shorten(expected), "got": shorten(got)}
    return {"check": shorten(source.strip()), "expected": "True", "got": "True" if ok else shorten(result)}


def expected_errors(function):
    """The 'with pytest.raises(...)' blocks of a test: checks that never use the word assert."""
    try:
        source, first = inspect.getsourcelines(function)
        body = ast.parse(textwrap.dedent("".join(source))).body[0].body
    except (OSError, TypeError, SyntaxError, IndexError, AttributeError):
        return []
    found = []
    for node in body:
        if isinstance(node, ast.With) and isinstance(call := node.items[0].context_expr, ast.Call):
            if ast.unparse(call.func) in ("pytest.raises", "raises") and call.args:
                found.append((first + node.lineno - 1, first + node.end_lineno - 1, "; ".join(ast.unparse(line) for line in node.body), ast.unparse(call.args[0])))
    return found


def entry(item):
    if item.nodeid not in tests:
        module = item.location[0].replace("\\", "/")
        modules.setdefault(module, titles(getattr(getattr(item, "module", None), "__doc__", None), module.rsplit("/", 1)[-1].removesuffix(".py")))
        name = getattr(item, "originalname", None) or item.name
        case = item.name[len(name):]
        function = getattr(item, "function", None)
        tests[item.nodeid] = {"module": module, "name": item.name, "title": titles(getattr(function, "__doc__", None), name),
                              "case": case, "status": "passed", "seconds": 0, "checks": [], "more": 0, "detail": ""}
    return tests[item.nodeid]


def pytest_assertion_pass(item, lineno, orig, expl):
    test = entry(item)
    if len(test["checks"]) < MAX_CHECKS:
        test["checks"].append({"line": lineno, "ok": True} | split_check(orig, expl.split("\n")[0], True))
    else:
        test["more"] += 1


def failed_check(item, report, error):
    """Finds the assert that failed, to show it like the others."""
    crash = getattr(report.longrepr, "reprcrash", None)
    first = (crash.message if crash else str(error)).split("\n")[0]
    if first.startswith("Failed: DID NOT RAISE"):
        return None
    row = {"line": getattr(crash, "lineno", 0), "ok": False, "check": "", "expected": "", "got": shorten(first)}
    if isinstance(error, AssertionError) and crash:
        try:
            with open(crash.path, encoding="utf-8") as file:
                tree = ast.parse(file.read())
            node = next(n for n in ast.walk(tree) if isinstance(n, ast.Assert) and n.lineno <= crash.lineno <= n.end_lineno)
            result = first.removeprefix("AssertionError: ").removeprefix("assert ")
            row |= split_check(ast.unparse(node.test), result, False)
        except (OSError, SyntaxError, StopIteration):
            pass
    return row


def failure_line(item, call):
    """The line of the test itself where it stopped (the error may come from deeper code)."""
    code = getattr(getattr(item, "function", None), "__code__", None)
    lines = [step.lineno + 1 for step in call.excinfo.traceback if step.frame.code.raw is code]
    return lines[0] if lines else 0


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield  # pytest builds its own report first
    test = entry(item)
    test["seconds"] += report.duration
    stopped_at = None
    if report.failed:
        test["status"] = "failed"
        test["detail"] = str(report.longrepr)[:6000]
        stopped_at = failure_line(item, call)
        if row := failed_check(item, report, call.excinfo.value):
            test["checks"].append(row)
    elif report.skipped and test["status"] != "failed":
        test["status"] = "skipped"
        test["detail"] = str(call.excinfo.value) if call.excinfo else ""
    if report.when == "call" and not report.skipped:
        for start, end, action, error in expected_errors(getattr(item, "function", None)):
            if stopped_at is None or end < stopped_at:
                got = f"error:{error}"
            elif start <= stopped_at <= end and "DID NOT RAISE" in str(call.excinfo.value):
                got = "none"
            else:
                continue  # the test stopped before this check, or on another error already listed
            test["checks"].append({"line": start, "ok": got != "none", "check": shorten(action), "expected": f"error:{error}", "got": got})
        test["checks"].sort(key=lambda check: check["line"])
    return report


def pytest_collectreport(report):
    if report.failed:
        collect_errors.append({"file": report.nodeid, "detail": str(report.longrepr)[:6000]})


def pytest_sessionfinish(session):
    for test in tests.values():
        test["seconds"] = round(test["seconds"], 3)
        for check in test["checks"]:
            del check["line"]
    with open(os.environ["QAFORGE_RESULTS"], "w", encoding="utf-8") as file:
        json.dump({"modules": modules, "list": list(tests.values()), "unreadable": collect_errors}, file, ensure_ascii=False)
