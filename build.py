"""Build the notebooks and README from the course's own scripts on tactical-insights.com.

The scripts live in the site's Angular source (CODE_ONE / CODE_TWO in each chapter page),
so the site stays the single source: change a script there, then run this again.

    python build.py --site ../bet_fast/frontend/src/app --repo OWNER/football-ml
"""
import argparse
import json
import pathlib
import re

SITE = "https://tactical-insights.com/machine-learning"
PLAYLIST = "https://www.youtube.com/playlist?list=PLHyWSKLMiHn8"
LEAGUES = "1 Premier League, 2 LaLiga, 3 Serie A, 4 Bundesliga, 5 Champions League, 6 Ligue 1, 7 Primeira Liga"


def chapters(app):
    """(slug, title, page file stem) in course order."""
    text = (app / "ml-page/chapters.ts").read_text(encoding="utf-8")
    pairs = re.findall(r"^    slug: '([a-z-]+)',\n    title: '([^']+)'", text, re.M)
    routes = (app / "app.routes.ts").read_text(encoding="utf-8")
    out = []
    for slug, title in pairs:
        m = re.search(rf"path: 'machine-learning/{slug}', loadComponent: \(\) => import\('\./ml-page/([a-z-]+)'\)", routes)
        assert m, f"no route for {slug}"
        out.append((slug, title, m.group(1)))
    return out


def scripts(ts):
    """CODE_ONE, CODE_TWO as plain Python, league set to 1."""
    out = []
    for name in ("CODE_ONE", "CODE_TWO"):
        m = re.search(rf"const {name} = \(league: number\) => `(.*?)`;\n", ts, re.S)
        if not m:
            return out
        code = m.group(1).replace("${league}", "1")
        code = re.sub(r"\\(.)", r"\1", code)  # undo JS template escapes: \\n -> \n, \` -> `
        assert "${" not in code, f"{name} has another placeholder"
        # Jupyter's stdout has no reconfigure() and already prints UTF-8.
        code = re.sub(r"^sys\.stdout\.reconfigure\(.*\n", "", code, flags=re.M)
        if "sys." not in code:
            code = code.replace("import sys\n", "")
        out.append(code.strip() + "\n")
    return out


def headings(html):
    """The <h2> above each script on the programming-exercise page."""
    block = html.split("@case ('programming-exercise')", 1)[1]
    out, last = [], ""
    for m in re.finditer(r"<h2>(.*?)</h2>|copy\(code(One|Two)\(\)\)", block, re.S):
        if m.group(1):
            last = re.sub(r"<[^>]+>|\s+", " ", m.group(1)).strip()
        else:
            out.append(last)
    return out


def cell(kind, text):
    c = {"cell_type": kind, "metadata": {}, "source": text.splitlines(keepends=True)}
    if kind == "code":
        c.update(execution_count=None, outputs=[])
    return c


def colab(repo, path):
    return f"[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/{repo}/blob/main/{path})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True, help="the site's frontend/src/app folder")
    ap.add_argument("--repo", required=True, help="GitHub owner/name, for the Colab links")
    args = ap.parse_args()
    app, root = pathlib.Path(args.site), pathlib.Path(__file__).parent
    (root / "notebooks").mkdir(exist_ok=True)

    rows = []
    for n, (slug, title, stem) in enumerate(chapters(app), 1):
        codes = scripts((app / f"ml-page/{stem}.ts").read_text(encoding="utf-8"))
        if not codes:
            continue  # chapter without a programming exercise
        html = (app / f"ml-page/{stem}.html").read_text(encoding="utf-8")
        heads = headings(html)
        assert len(heads) == len(codes), f"{slug}: {len(heads)} headings, {len(codes)} scripts"
        page = f"{SITE}/{slug}/programming-exercise"
        path = f"notebooks/{n:02}-{slug}.ipynb"
        cells = [cell("markdown",
                      f"# {n}. {title}\n\n{colab(args.repo, path)}\n\n"
                      f"The explanation, the interactive board and the tasks for these scripts are on the course page: "
                      f"**[{title}: programming exercise]({page})**. "
                      f"Short videos on the ideas: [YouTube playlist]({PLAYLIST}).\n\n"
                      f"Every script downloads live data from the Tactical Insights API, so your numbers will differ from "
                      f"the example output on the site. Change `LEAGUE` to try another league: {LEAGUES}.")]
        for head, code in zip(heads, codes):
            cells += [cell("markdown", f"## {head}"), cell("code", code)]
        nb = {"cells": cells, "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"},
                                            "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
        (root / path).write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        rows.append(f"| {n} | [{title}]({SITE}/{slug}) | [notebook]({path}) | {colab(args.repo, path)} |")

    readme = (root / "README.template.md").read_text(encoding="utf-8")
    (root / "README.md").write_text(readme.replace("{{TABLE}}", "\n".join(rows)).replace("{{REPO}}", args.repo), encoding="utf-8")
    print(f"{len(rows)} notebooks")


if __name__ == "__main__":
    main()
