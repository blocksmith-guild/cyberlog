#!/bin/sh
# Build the blog locally: branded heroes -> Jekyll site in _site/ (incl. feed.xml) -> checks.
#   ./build.sh            build and check
#   ./build.sh serve      build, check, then preview at http://127.0.0.1:4000/
#   ./build.sh --force    regenerate every hero
# GitHub Pages rebuilds the site itself on push; commit the heroes in assets/heroes/ (not _site/).
set -eu
cd "$(dirname "$0")"
force=""; serve=""
for a in "$@"; do case "$a" in --force) force="--force" ;; serve) serve=1 ;; *) echo "usage: $0 [serve] [--force]" >&2; exit 2 ;; esac; done

python3 scripts/heroes.py $force
JEKYLL_ENV=production jekyll build --quiet

python3 - <<'PY'
import os, re, sys, xml.etree.ElementTree as ET
ok = True
def fail(m):
    global ok; ok = False; print('FAIL:', m)
rss = ET.parse('_site/feed.xml').getroot()          # raises if the feed is not well-formed XML
items = rss.findall('./channel/item')
posts = [f for f in os.listdir('_posts') if not f.startswith('.')]
if len(items) != min(len(posts), 20): fail(f'feed has {len(items)} items for {len(posts)} posts')
M = '{http://search.yahoo.com/mrss/}content'
for it in items:
    link = it.findtext('link'); hero = it.find(M)
    path = link.split('blog.digitalsmith.ch', 1)[-1]
    if not os.path.isfile('_site' + path + 'index.html'): fail('post page missing for ' + link)
    if hero is None or not os.path.isfile('_site' + hero.get('url').split('blog.digitalsmith.ch', 1)[-1]): fail('hero missing for ' + link)
    if not (it.findtext('description') or '').strip(): fail('empty description for ' + link)
if not os.path.isfile('_site/CNAME'): fail('CNAME not in the build')
for f in ('build.sh', 'scripts/heroes.py', 'README.md'):
    if os.path.exists('_site/' + f): fail(f + ' published')
print(f"feed.xml OK: {len(items)} item(s), all with page and hero" if ok else 'checks failed')
sys.exit(0 if ok else 1)
PY
echo "site built in $(pwd)/_site"
[ -z "$serve" ] || exec jekyll serve --skip-initial-build --no-watch --host 127.0.0.1 --port 4000
