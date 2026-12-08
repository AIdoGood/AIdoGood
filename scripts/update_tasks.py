"""Mark project tasks whose GitHub issue or pull request is closed.

A task in projects.json can link to an issue or pull request. Once that is
closed the work is done, so the task gets "done": true and the site stops
listing it under "How you can help". A task whose issue is reopened loses the
flag again. Tasks without such a link are left alone.
Run: python scripts/update_tasks.py
"""
import json
import os
import re
import sys
import urllib.error

from update_volunteers import ROOT, get

LINK = re.compile(r"^https://github\.com/([\w.-]+/[\w.-]+)/(?:issues|pull)/(\d+)/?$")


def main():
    path = os.path.join(ROOT, "projects.json")
    projects = json.load(open(path))
    changed = 0
    for p in projects:
        for t in p.get("tasks") or []:
            m = LINK.match(t.get("url", "")) if isinstance(t, dict) else None
            if not m:
                continue
            try:
                state = get(f"repos/{m.group(1)}/issues/{m.group(2)}")["state"]
            except urllib.error.HTTPError as e:
                print(f"skip {t['url']}: HTTP {e.code}", file=sys.stderr)
                continue
            done = state == "closed"
            if done != t.get("done", False):
                if done:
                    t["done"] = True
                else:
                    t.pop("done", None)
                changed += 1
    if changed:
        with open(path, "w") as f:
            f.write(json.dumps(projects, indent=2, ensure_ascii=False) + "\n")
    print(f"{changed} task(s) changed")


if __name__ == "__main__":
    main()
