"""store/*.md 의 표시 구간 글자 수를 Play 한도와 대조한다. python3 store/check_lengths.py"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIMITS = {"short-ko": 80, "short-en": 80, "full-ko": 4000, "full-en": 4000}
TITLES = ("집중열차 - Focus Train", "Focus Train - Rail Focus Timer")

ok = True
listing = open(os.path.join(HERE, "listing.md"), encoding="utf-8").read()
for key, limit in LIMITS.items():
    text = re.search(rf"<!-- {key} -->\n(.*?)\n<!-- /{key} -->", listing, re.S).group(1)
    ok &= len(text) <= limit
    print(f"{key:12} {len(text):5} / {limit}  {'OK' if len(text) <= limit else 'OVER'}")
notes = open(os.path.join(HERE, "release-notes.md"), encoding="utf-8").read()
for lang in ("ko-KR", "en-US"):
    text = re.search(rf"<{lang}>\n(.*?)\n</{lang}>", notes, re.S).group(1)
    ok &= len(text) <= 500
    print(f"notes-{lang:6} {len(text):5} / 500  {'OK' if len(text) <= 500 else 'OVER'}")
for title in TITLES:
    ok &= len(title) <= 30
    print(f"title        {len(title):5} / 30   {title}")
sys.exit(0 if ok else 1)
