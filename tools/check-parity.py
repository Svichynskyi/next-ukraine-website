#!/usr/bin/env python3
"""Check that the Ukrainian and English pages are structurally identical.

The two pages are maintained by hand, and the thing that must never drift is
their skeleton: same elements, same classes, same ids. That is what lets the
UA/EN switch land on the same place in the other language, and what keeps one
stylesheet describing both. Only the language switch itself is allowed to
differ — on /, the current language is a button and EN is a link; on /en/ it
is the other way round.

    python3 tools/check-parity.py

Exits non-zero and prints a diff if anything else moved.
"""
import difflib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
UK = ROOT / "site" / "index.html"
EN = ROOT / "site" / "en" / "index.html"

TAG = re.compile(r"<([a-zA-Z][\w-]*)((?:\s[^<>]*)?)/?>")
CLASS = re.compile(r'\bclass="([^"]*)"')
ID = re.compile(r'\bid="([^"]*)"')


def skeleton(path):
    """Every element as `tag.class#id`, with text, comments and scripts gone."""
    html = path.read_text(encoding="utf-8")
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    html = re.sub(r"<script\b.*?</script>", "", html, flags=re.S)
    out = []
    for tag, attrs in TAG.findall(html):
        cls = CLASS.search(attrs)
        idv = ID.search(attrs)
        out.append(f"{tag}.{cls.group(1) if cls else ''}#{idv.group(1) if idv else ''}")
    return out


def main():
    uk, en = skeleton(UK), skeleton(EN)
    diff = [
        line
        for line in difflib.unified_diff(uk, en, "uk", "en", lineterm="", n=0)
        if line[:1] in "+-" and line[:3] not in ("+++", "---")
    ]

    # The switch flips button/link around, so those four lines are expected.
    expected = {"+a.lang__opt#", "-a.lang__opt#", "+span.lang__sep#", "-span.lang__sep#"}
    unexpected = [line for line in diff if line not in expected]

    ids_uk = set(ID.findall(UK.read_text(encoding="utf-8")))
    ids_en = set(ID.findall(EN.read_text(encoding="utf-8")))
    missing = (ids_uk ^ ids_en)

    print(f"uk: {len(uk)} elements · en: {len(en)} elements")

    if missing:
        print("ids present in only one page:", ", ".join(sorted(missing)))
    if unexpected:
        print("unexpected structural differences:")
        for line in unexpected:
            print("   ", line)

    if missing or unexpected:
        return 1
    print("in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main())
