"""Every page needs og:title/og:description/og:image, or a shared link shows no
preview on social media (the bug fixed for mentors.html and volunteers.html in #44).
404.html was missed, and its description was still mentors.html's copy-pasted text.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
PAGES = ["index.html", "mentors.html", "project.html", "volunteers.html", "404.html"]


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return f.read()


def og(html, prop):
    m = re.search(r'<meta property="og:%s" content="([^"]*)">' % prop, html)
    return m.group(1) if m else None


def meta_description(html):
    m = re.search(r'<meta name="description" content="([^"]*)">', html)
    return m.group(1) if m else None


def test_every_page_has_the_three_og_tags():
    for name in PAGES:
        html = read(name)
        for prop in ("title", "description", "image"):
            assert og(html, prop), f"{name} is missing og:{prop}"


def test_404_does_not_reuse_another_pages_description():
    others = {og(read(n), "description") for n in PAGES if n != "404.html"}
    assert og(read("404.html"), "description") not in others

    standard_others = {meta_description(read(n)) for n in PAGES if n != "404.html"}
    assert meta_description(read("404.html")) not in standard_others


if __name__ == "__main__":
    test_every_page_has_the_three_og_tags()
    test_404_does_not_reuse_another_pages_description()
    print("ok")
