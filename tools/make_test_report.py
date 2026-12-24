"""The published test report: docs/test-report (feature list, every test case with steps, results and pictures).

    python tools/make_test_report.py APPLE_SILICON_RESULTS INTEL_RESULTS [LINUX_RESULTS]

Each folder holds the output of tests/mac/run_suites.sh, tests/mac/native_e2e.py (native/) and tests/mac/app_e2e.sh (app/). GitHub
Actions pushes them to the branches mac-suites-* and mac-e2e-*. LINUX_RESULTS only adds the measured use of interface functions,
because WebKit cannot measure it. Reads tests/test_cases.txt. Fails when a scenario has no test case line, or a line no scenario."""
from __future__ import annotations

import csv
import json
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tests" / "e2e")]
os.environ["E2E_MAC_UI"] = "1"
import mac_ui  # noqa: E402
OUT = ROOT / "docs" / "test-report"
WIDTH, QUALITY = 1000, 58


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def catalogue() -> list[dict]:
    area, out = "", []
    for line in (ROOT / "tests" / "test_cases.txt").read_text("utf-8").splitlines():
        line = line.rstrip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("["):
            area = line.strip("[]")
            continue
        suite, start, steps = line.split("|", 2)
        out.append({"area": area, "suite": suite if suite == "native" else suite + "_sweep", "start": mac_ui.report(start), "steps": [mac_ui.report(s.strip()) for s in steps.split(";")]})
    return out


def results(folder: Path) -> dict[str, dict]:
    res = {}
    for f in sorted(folder.glob("*_sweep/ui_results.json")):
        res[f.parent.name] = dict(json.loads(f.read_text("utf-8")), folder=f.parent)
    if (folder / "native/results.json").exists():
        res["native"] = dict(json.loads((folder / "native/results.json").read_text("utf-8")), folder=folder / "native")
    return res


def match(cases: list[dict], res: dict) -> list[str]:
    problems, taken = [], set()
    for c in cases:
        steps = res.get(c["suite"], {}).get("steps", [])
        hits = [s for s in steps if s["title"].startswith(c["start"])]
        if len(hits) != 1:
            problems.append(f"{c['suite']}: '{c['start']}' matches {len(hits)} scenarios")
            continue
        c["run"] = hits[0]
        if (c["suite"], hits[0]["id"]) in taken:
            problems.append(f"{c['suite']}: scenario {hits[0]['id']} has two test cases")
        taken.add((c["suite"], hits[0]["id"]))
    for name, r in res.items():
        for s in r["steps"]:
            if (name, s["id"]) not in taken:
                problems.append(f"{name}: no test case for {s['id']} '{s['title']}'")
    return problems


def picture(src: Path, dest: Path, width=WIDTH) -> None:
    from PIL import Image
    im = Image.open(src).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(dest, "WEBP", quality=QUALITY, method=6)


def pictures(c: dict, res: dict) -> list[tuple[str, str]]:
    """(file, caption): the scenario's own evidence pictures first, else its last screen."""
    shots = res[c["suite"]]["folder"] / "screenshots"
    sid = c["run"]["id"]
    extra = sorted(p for p in ([] if c["suite"] == "native" else shots.glob(f"{sid}*.png")) if p.name != c["run"].get("shot"))
    pages = [p for p in extra if re.match(rf"{sid}__?(page|panel|settings)_|{sid}_[a-z]", p.name) and c["suite"] == "complete_sweep"]
    single = [p for p in extra if re.match(rf"{sid}[a-z]_", p.name)]
    main = [shots / c["run"]["shot"]] if c["run"].get("shot") and (shots / c["run"]["shot"]).exists() else []
    if pages:
        return [(str(p), p.stem.split("_")[-1].replace("-", " ")) for p in pages]
    if c["suite"] in ("complete_sweep", "brain_tools_sweep", "chat_sweep", "capture_sweep") and single:
        return [(str(single[0]), "")]
    return [(str(p), "") for p in main[:1] or single[:1]]


def text(s: str) -> str:
    return s.replace("|", "\\|").replace("<", "&lt;").replace("\n", " ")


def coverage(*folders: Path) -> dict:
    routes, tools, js = set(), set(), defaultdict(dict)
    for f in (f for d in folders for f in (d / "trace").glob("*.json")):
        d = json.loads(f.read_text("utf-8"))
        routes |= set(d["routes"])
        tools |= set(d["tools"])
        for k, v in d["js"].items():
            for fn, n in v.items():
                js[k][fn] = js[k].get(fn, 0) + n
    known = {f"{m} {p}" for m, p in re.findall(r'add_(get|post|put|delete)\("([^"]+)"', (ROOT / "dvsynq/server.py").read_text("utf-8"))}
    reg = set(re.findall(r'^        add\("([a-z_0-9]+)"', (ROOT / "dvsynq/ai/agent.py").read_text("utf-8"), re.M))
    return {"routes": known, "routes_hit": known & routes, "tools": reg, "tools_hit": reg & tools,
            "js": sum(map(len, js.values())), "js_hit": sum(1 for v in js.values() for n in v.values() if n)}


def feature_page(inv: dict, version: str) -> str:
    o = [f"# Features of DVSynq {version}", "", "[Test report](README.md)", "",
         "This list is read from the running application, so nothing is missing. The tests use every menu entry, shortcut, setting, session page, text tool, theme, provider protocol and AI tool.", ""]

    def table(title, head, rows, intro=""):
        o.extend([f"## {title}", ""] + ([intro, ""] if intro else []) + ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)])
        o.extend("| " + " | ".join(text(str(x)) for x in r) + " |" for r in rows)
        o.append("")
    table("Menus", ["Menu", "Entries"], [("AI" if k == "ai" else k.capitalize(), ", ".join(v)) for k, v in inv["menus"].items()])
    table("Panels", ["Panel", "What it is for"], inv["panels"])
    table("Session settings", ["Page", "Settings"], [(k, ", ".join(v)) for k, v in inv["session_pages"].items()])
    table("Program settings", ["Page", "Settings"], [(k, ", ".join(v)) for k, v in inv["settings"].items()])
    table("Right-click menus", ["Menu", "Entries"], [(k, ", ".join(v)) for k, v in inv["context_menus"].items()])
    table("Keyboard shortcuts", ["Keys", "Action"], [(f"`{k}`", v) for k, v in inv["shortcuts"]])
    table("Text workbench", ["Group", "Tools"], [(k, ", ".join(v)) for k, v in inv["text_tools"].items()])
    table("Themes", ["Kind", "Choices"], [(k, ", ".join(v)) for k, v in inv["themes"].items()])
    table("AI providers", ["Providers"], [(", ".join(inv["providers"]),)], "Any other OpenAI- or Anthropic-compatible API can be added.")
    table("Tools of the AI assistant", ["Tool", "What it does"], inv["ai_tools"], "Tools that reach a host, a file, a network or a program always ask first.")
    table("Console commands", ["Command", "What it does"], [(f"`dvsynq {a}`", b) for a, b in inv["cli"]])
    table("Connection types", ["Type"], [(x,) for x in inv["protocols"]])
    return "\n".join(o)


def main() -> int:
    folder, intel, linux = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]) if len(sys.argv) > 3 else None
    from dvsynq import __version__
    cases, res = catalogue(), results(folder)
    problems, res2 = match(cases, res), results(intel)
    for c in cases:
        c["intel"] = next((x for x in res2.get(c["suite"], {}).get("steps", []) if x["title"].startswith(c["start"])), None)
        if not c["intel"]:
            problems.append(f"{c['suite']}: '{c['start']}' did not run on Intel")
    if problems:
        print("\n".join(problems))
        return 1
    shutil.rmtree(OUT, ignore_errors=True)
    (OUT / "images").mkdir(parents=True)
    def tests(d):
        t = (d / "unit.log").read_text("utf-8").strip().splitlines()[-1] if (d / "unit.log").exists() else "not recorded"
        return re.sub(r" in .*|=+|, \d+ warnings?", "", t).strip()
    unit, unit2 = tests(folder), tests(intel)
    areas = defaultdict(list)
    for n, c in enumerate(cases, 1):
        c["id"] = f"TC-{n:03d}"
        areas[c["area"]].append(c)
    checks = sum(len(c["run"]["checks"]) for c in cases)
    checks2 = sum(len(c["intel"]["checks"]) for c in cases)
    word = {"PASS": "✅ Passed", "FAIL": "❌ Failed", "SKIP": "➖ Skipped"}
    with open(OUT / "test-cases.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["ID", "Area", "Test case", "Steps", "Expected results", "Apple silicon", "Intel", "Seconds"])
        for c in cases:
            w.writerow([c["id"], c["area"], c["run"]["title"], "\n".join(f"{i}. {s}" for i, s in enumerate(c["steps"], 1)),
                        "\n".join(f"{'OK' if k['ok'] else 'FAILED'}: {k['name']}" for k in c["run"]["checks"]), c["run"]["status"], c["intel"]["status"], c["run"].get("seconds", "")])
    index = []

    def passed(cs, k):
        skip = sum(c[k]["status"] == "SKIP" for c in cs)
        return f"{sum(c[k]['status'] == 'PASS' for c in cs)} of {len(cs) - skip}" + (f", {skip} skipped" if skip else "")

    def app(d):
        lines = (d / "app/results.txt").read_text("utf-8").splitlines() if (d / "app/results.txt").exists() else []
        ok = [ln for ln in lines if ln.strip().lower().startswith(("ok", "pass"))]
        return f"{len(ok)} of {len([ln for ln in lines if re.match(r'(?i) *(ok|pass|fail)', ln)])}"
    for area, cs in areas.items():
        page = [f"# {area}", "", f"[Test report](README.md) · {len(cs)} test cases", ""]
        for c in cs:
            r = c["run"]
            page += [f"## {c['id']} {r['title']}", "", f"Apple silicon: **{word[r['status']]}** · {r.get('seconds', 0)} s. Intel: **{word[c['intel']['status']]}** · {c['intel'].get('seconds', 0)} s.", "", "**Steps**", ""]
            page += [f"{i}. {text(s)}" for i, s in enumerate(c["steps"], 1)] + ["", "**Checked results**", ""]
            page += [f"- {'✅' if k['ok'] else '❌'} {text(k['name'])}" for k in r["checks"]]
            page += [f"- ❌ On Intel: {text(k['name'])}" for k in c["intel"]["checks"] if not k["ok"]]
            if r["status"] == "SKIP":
                page.append(f"- Not run on this machine: {text(str(r.get('skip') or 'needs something this machine does not have'))}")
            page.append("")
            pics = pictures(c, res)
            for i, (src, cap) in enumerate(pics):
                name = f"{c['id'].lower()}{'-' + slug(cap) if cap else '-' + str(i) if i else ''}.webp"
                picture(Path(src), OUT / "images" / name, 760 if len(pics) > 1 else WIDTH)
                page += [f"![{c['id']}: {text(cap or r['title'])}](images/{name})", ""]
        (OUT / (slug(area) + ".md")).write_text("\n".join(page), "utf-8")
        index.append(f"| [{area}]({slug(area)}.md) | {len(cs)} | {sum(len(c['run']['checks']) for c in cs)} | {passed(cs, 'run')} | {passed(cs, 'intel')} |")
    inv = json.loads((folder / "complete_sweep" / "inventory.json").read_text("utf-8"))
    (OUT / "features.md").write_text(feature_page(inv, __version__), "utf-8")
    cov = coverage(folder, intel)
    js = coverage(linux) if linux else {"js": 0, "js_hit": 0}
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    pct = lambda a, b: f"{a} of {b} ({100 * a // max(b, 1)}%)"  # noqa: E731
    notes = (ROOT / "tests" / "report_notes.md").read_text("utf-8").strip()
    readme = [f"# Test report: DVSynq {__version__}", "",
              "| | Apple silicon | Intel |", "|---|---|---|",
              f"| macOS | {res['native']['macos']} | {res2['native']['macos']} |",
              f"| Test cases passed | **{passed(cases, 'run')}** | **{passed(cases, 'intel')}** |",
              f"| Single results checked | {checks} | {checks2} |",
              f"| Installed app from the DMG | {app(folder)} checks | {app(intel)} checks |",
              f"| Unit tests | {unit} | {unit2} |",
              "| Kubernetes behind `kubectl` | sample data | a real cluster in the Kubernetes panel tests |", "",
              f"Run on {min(r['started'] for r in res.values() if r.get('started'))[:10]} on GitHub's Macs, for commit `{commit}`.", "",
              "- [Feature list](features.md): every menu entry, setting, shortcut, AI tool and command",
              "- [test-cases.csv](test-cases.csv): all test cases with steps and results, for Excel or a test management tool", "",
              "## Results", "", "| Area | Test cases | Results checked | Passed on Apple silicon | Passed on Intel |", "|---|---|---|---|---|", *index, "",
              "## How complete the tests are", "", "Measured while the tests ran, not estimated:", "",
              "| Part | Reached by the end-to-end tests |", "|---|---|",
              f"| Tools of the AI assistant | {pct(len(cov['tools_hit']), len(cov['tools']))} |",
              f"| API addresses | {pct(len(cov['routes_hit']), len(cov['routes']))} |",
              *([f"| Functions of the interface (measured with the same tests in Chrome) | {pct(js['js_hit'], js['js'])} |"] if js["js"] else []), "", notes, ""]
    (OUT / "README.md").write_text("\n".join(readme), "utf-8")
    size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6
    print(f"{len(cases)} test cases, {checks} checks, {len(list((OUT / 'images').iterdir()))} pictures, {size:.1f} MB")
    print("API not reached:", sorted(cov["routes"] - cov["routes_hit"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
