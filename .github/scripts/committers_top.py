"""Update the committers.top badge in README.md from committers.top's JSON."""

import json
import re
import sys
import urllib.parse
import urllib.request

USER = "shenxianpeng"
COUNTRY = "lithuania"
LIST = "user_public"  # the "Public contributions" ranking
README = "README.md"

url = f"https://committers.top/rank_only/{COUNTRY}.json"
with urllib.request.urlopen(url, timeout=30) as resp:
    data = json.load(resp)

users = data.get(LIST, [])
if USER not in users:
    print(f"{USER} is not in {LIST} on {url}; leaving README unchanged")
    sys.exit(0)

rank = users.index(USER) + 1
title = data.get("title", COUNTRY.title())
label = urllib.parse.quote(f"{title} #{rank}".replace("-", "--").replace("_", "__").replace(" ", "_"))
badge = (
    f'<a href="https://committers.top/{COUNTRY}_public">'
    f'<img src="https://img.shields.io/badge/committers.top-{label}-1D6A4B'
    f'?style=flat&logo=github&logoColor=white&labelColor=24292f" '
    f'alt="committers.top rank: {title} #{rank}, public contributions" height="20"></a>'
)

with open(README, encoding="utf-8") as f:
    text = f.read()

pattern = re.compile(r'<a href="https://committers\.top/[^"]*">.*?</a>')
if not pattern.search(text):
    sys.exit("committers.top badge not found in README.md")

new = pattern.sub(lambda _: badge, text, count=1)
if new == text:
    print(f"Rank unchanged: {title} #{rank}")
else:
    with open(README, "w", encoding="utf-8") as f:
        f.write(new)
    print(f"Updated badge: {title} #{rank}")
