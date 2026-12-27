"""Regression test for merge_into() in scripts/update_volunteers.py.

issues and prs are sourced only from the GitHub API (README.md: "refreshes
them every 30 minutes from each project's public commits, issues and pull
requests"), so a live recount must be able to correct a stale or wrong
stored value downward. commits is the one field with a documented reason
to keep a higher stored number (commits under an email GitHub can't match
to a login), so it alone should floor against the live count instead of
being replaced by it.
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "update_volunteers", os.path.join(HERE, "..", "scripts", "update_volunteers.py")
)
update_volunteers = importlib.util.module_from_spec(spec)
spec.loader.exec_module(update_volunteers)


def test_issues_and_prs_follow_the_live_recount_down():
    v = {"commits": 0, "issues": 5, "prs": 3, "project": "p"}
    m = {"commits": 0, "issues": 2, "prs": 1, "dates": [], "times": []}
    update_volunteers.merge_into(v, m)
    assert v["issues"] == 2
    assert v["prs"] == 1


def test_commits_keeps_a_higher_hand_checked_value():
    v = {"commits": 10, "issues": 0, "prs": 0, "project": "p"}
    m = {"commits": 4, "issues": 0, "prs": 0, "dates": [], "times": []}
    update_volunteers.merge_into(v, m)
    assert v["commits"] == 10


def test_project_leads_are_excluded_from_their_own_project():
    """Every project lead whose GitHub activity on their own project would
    otherwise get counted must be in EXCLUDE, the same way other projects'
    leads already are (moqri, marcbal77, rey-zafarnejad, abdullah-al-bashit).
    hospital-price-transparency's leads were missing until now.
    """
    for login in ("farhadvf", "aryanjagani"):
        assert login in update_volunteers.EXCLUDE


if __name__ == "__main__":
    test_issues_and_prs_follow_the_live_recount_down()
    test_commits_keeps_a_higher_hand_checked_value()
    test_project_leads_are_excluded_from_their_own_project()
    print("ok")
