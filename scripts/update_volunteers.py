"""Refresh volunteers.json from each project's public GitHub activity.

For every project in projects.json that has a repo, counts each person's
commits, issues and pull requests, their first and last activity dates, and
the exact time of their latest activity (lastAt, used to sort the page).
Names, affiliations and profile links already in volunteers.json are kept;
new contributors are added with their GitHub name. Leads, mentors and bots
listed in EXCLUDE are skipped. Run: python scripts/update_volunteers.py
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
# project leads, mentors, maintainers' AI agents and bots: not listed as volunteers
EXCLUDE = {
    "moqri", "claude", "sarudak", "marcbal77", "rey-zafarnejad", "abdullah-al-bashit",
    "github-actions[bot]", "dependabot[bot]", "copilot", "web-flow",
}
APPLICATIONS = ("[Lead application]", "[Mentor]", "[Project]")


def get(path):
    """GET an API path, following pagination. Returns a list (or dict)."""
    url, out = f"{API}/{path}", []
    while url:
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                                   "User-Agent": "aidogood-volunteers"})
        if TOKEN:
            req.add_header("Authorization", f"Bearer {TOKEN}")
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = json.load(r)
                    link = r.headers.get("Link", "")
                break
            except urllib.error.HTTPError as e:
                if e.code in (403, 429, 502, 503) and attempt < 2:
                    time.sleep(10 * (attempt + 1))
                    continue
                raise
        if not isinstance(data, list):
            return data
        out += data
        url = next((p.split(";")[0].strip()[1:-1] for p in link.split(",") if 'rel="next"' in p), None)
    return out


def merge_into(v, m):
    """Merge a volunteer's live GitHub stats into their stored entry.

    issues and prs come only from the API, so the live recount always wins.
    commits can also be hand-checked (commits under an unmatched email), so
    a higher stored value is kept rather than overwritten by an undercount.
    """
    v["commits"] = max(v.get("commits") or 0, m["commits"])
    v["issues"] = m["issues"]
    v["prs"] = m["prs"]
    d = sorted(m["dates"] + [x for x in (v.get("first"), v.get("last")) if x])
    if d:
        v["first"], v["last"] = d[0], d[-1]
    # exact time of the latest activity; a hand-entered later date counts as that day
    t = max(m["times"] + [v["last"] + "T00:00:00Z"] if v.get("last") else m["times"], default="")
    if t:
        v["lastAt"] = t
    return v


def main():
    projects = json.load(open(os.path.join(ROOT, "projects.json")))
    path = os.path.join(ROOT, "volunteers.json")
    data = json.load(open(path))
    vols = data["volunteers"]
    # (login, project) -> entry; aliases let one person use several logins
    index = {}
    for v in vols:
        for login in [v.get("github")] + v.get("aliases", []):
            if login:
                index[(login.lower(), v["project"])] = v
    stats = {}  # (entry-key) -> counts

    def bump(login, project, kind, date):
        if not login or login.lower() in EXCLUDE or login.endswith("[bot]"):
            return
        key = (login.lower(), project)
        s = stats.setdefault(key, {"login": login, "project": project, "commits": 0,
                                   "issues": 0, "prs": 0, "dates": [], "times": []})
        if kind:
            s[kind] += 1
        s["dates"].append(date[:10])
        s["times"].append(date)

    for p in projects:
        repo = p.get("repo")
        if not repo:
            continue
        try:
            for c in get(f"repos/{repo}/commits?per_page=100"):
                login = (c.get("author") or {}).get("login")
                bump(login, p["id"], "commits", c["commit"]["author"]["date"])
            for i in get(f"repos/{repo}/issues?state=all&per_page=100"):
                if i["title"].startswith(APPLICATIONS):
                    continue  # applications to lead or mentor are not contributions
                bump(i["user"]["login"], p["id"], "prs" if i.get("pull_request") else "issues", i["created_at"])
        except urllib.error.HTTPError as e:
            print(f"skip {repo}: HTTP {e.code}", file=sys.stderr)
            continue

    # a login's saved name, affiliation and profile link, from whichever of
    # their existing rows (on another project) set them first
    by_login = {}
    for v in vols:
        for login in [v.get("github")] + v.get("aliases", []):
            if login:
                by_login.setdefault(login.lower(), v)

    added = 0
    merged = {}
    for key, s in stats.items():
        v = index.get(key)
        if v is None:
            saved = by_login.get(s["login"].lower())
            if saved:
                name, affiliation, url = saved["name"], saved["affiliation"], saved["url"]
            else:
                try:
                    u = get(f"users/{s['login']}")
                    name = u.get("name") or s["login"]
                except urllib.error.HTTPError:
                    name = s["login"]
                affiliation, url = "GitHub contributor", ""
            v = {"name": name, "affiliation": affiliation, "url": url, "github": s["login"],
                 "project": s["project"], "commits": 0}
            vols.append(v)
            index[key] = v
            added += 1
        m = merged.setdefault(id(v), {"v": v, "commits": 0, "issues": 0, "prs": 0, "dates": [], "times": []})
        for k in ("commits", "issues", "prs"):
            m[k] += s[k]
        m["dates"] += s["dates"]
        m["times"] += s["times"]

    for m in merged.values():
        merge_into(m["v"], m)

    # A row this script made (GitHub name, "GitHub contributor", no link) takes the
    # name, affiliation and link the same person already has on another project's row.
    # Run on every row, so rows made before the profile was saved are fixed too.
    saved = {}
    for v in vols:
        if v.get("url") or v.get("affiliation") not in ("", "GitHub contributor"):
            for login in [v.get("github")] + v.get("aliases", []):
                if login:
                    saved.setdefault(login.lower(), v)
    for v in vols:
        s = saved.get((v.get("github") or "").lower())
        if s and s is not v and v.get("affiliation") == "GitHub contributor" and not v.get("url"):
            v["name"], v["affiliation"], v["url"] = s["name"], s["affiliation"], s.get("url", "")

    data["asOf"] = dt.date.today().isoformat()
    json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)
    open(path, "a").write("\n")
    print(f"{len(vols)} volunteer rows, {added} new")


if __name__ == "__main__":
    main()
