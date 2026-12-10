#!/usr/bin/env python3
"""Generate a branded hero (1200x630 JPEG, also used as the social preview) for every post in _posts/.

Output: assets/heroes/<slug>.jpg, where <slug> is the post file name without the date (Jekyll's page.slug).
A hero is rebuilt only when its post, its background or this script is newer, or with --force.

Front matter used:  title, date, tags (first one is the kicker),
                    hero_bg (optional: file in $BRAND_DIR/backgrounds/ or a path relative to $BRAND_DIR),
                    hero_title (optional: shorter title for the image).
Brand assets come from $BRAND_DIR (default ~/Pictures/images/assets/blockSmith/branding); only the
generated JPEGs are committed. Needs: python3-yaml, ImageMagick (convert), rsvg-convert, fonts Anton + Inter.
"""
import base64, datetime, html, os, re, subprocess, sys, tempfile
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND = os.path.expanduser(os.environ.get('BRAND_DIR', '~/Pictures/images/assets/blockSmith/branding'))
DEFAULT_BG = 'padlocks/bsu-bg-vyxyc-167.png'           # BRAND.md "background image"
WORDMARK = 'bsu-white-red-logo.svg'                     # BRAND.md wordmark for the dark theme
W, H = 1200, 630
RED, CYAN, CBLUE, NAVY = '#ff0031', '#00e5ff', '#6eb4fc', '#070b14'

def front_matter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'---\s*\n(.*?)\n---', text, re.S)
    return yaml.safe_load(m.group(1)) if m else {}

def find_bg(name):
    for p in (os.path.join(BRAND, 'backgrounds', name), os.path.join(BRAND, name)):
        if os.path.isfile(p):
            return p
    sys.exit(f'hero_bg not found: {name} (looked in {BRAND}/backgrounds and {BRAND})')

def data_uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode(open(path, 'rb').read()).decode()

def wrap(words, size, width):
    """Greedy wrap for Anton (condensed): about 0.45 em per character."""
    per = max(1, int(width / (size * 0.45)))
    lines, cur = [], []
    for w in words:
        if cur and len(' '.join(cur + [w])) > per:
            lines.append(cur); cur = []
        cur.append(w)
    if cur: lines.append(cur)
    return lines

def title_lines(title):
    # The part after the first ". " / ": " / "? " is the red accent, as on the landing page.
    m = re.search(r'([.:?!])\s+', title)
    head, tail = (title[:m.end(1)], title[m.end():]) if m else (title, '')
    words = [(w, False) for w in head.split()] + [(w, True) for w in tail.split()]
    for size in (92, 84, 76, 68, 60, 54, 48):
        lines = wrap([w for w, _ in words], size, 780)
        if len(lines) <= 4 and len(lines) * size * 1.08 <= 330:
            break
    out, i = [], 0
    for line in lines:
        out.append(words[i:i + len(line)]); i += len(line)
    return out, size

def build_svg(meta, bg_jpg, logo):
    lines, size = title_lines(str(meta.get('hero_title') or meta['title']))
    lead = size * 1.08
    y0 = 300 - (len(lines) - 1) * lead / 2 + size * 0.35
    text = []
    for k, line in enumerate(lines):
        spans = ' '.join(f'<tspan fill="{RED if red else "#ffffff"}">{html.escape(w)}</tspan>' for w, red in line)
        text.append(f'<text xml:space="preserve" x="72" y="{y0 + k * lead:.0f}" font-family="Anton" font-size="{size}" letter-spacing="0.5">{spans}</text>')
    tags = meta.get('tags') or []
    kicker = html.escape(str(tags[0]).replace('-', ' ').upper()) if tags else 'BLOG'
    d = meta.get('date')
    if isinstance(d, str): d = datetime.datetime.fromisoformat(d[:10])
    date = d.strftime('%-d %b %Y') if d else ''
    ky = y0 - size * 0.95 - 26
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
 <linearGradient id="fade" x1="0" x2="1" y1="0" y2="0">
  <stop offset="0" stop-color="{NAVY}" stop-opacity="0.96"/><stop offset="0.45" stop-color="{NAVY}" stop-opacity="0.86"/>
  <stop offset="0.75" stop-color="{NAVY}" stop-opacity="0.35"/><stop offset="1" stop-color="{NAVY}" stop-opacity="0.1"/>
 </linearGradient>
 <linearGradient id="bottom" x1="0" x2="0" y1="0" y2="1">
  <stop offset="0.6" stop-color="{NAVY}" stop-opacity="0"/><stop offset="1" stop-color="{NAVY}" stop-opacity="0.85"/>
 </linearGradient>
 <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{CBLUE}" stroke-opacity="0.07"/></pattern>
</defs>
<image xlink:href="{data_uri(bg_jpg, 'image/jpeg')}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice"/>
<rect width="{W}" height="{H}" fill="url(#fade)"/><rect width="{W}" height="{H}" fill="url(#bottom)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>
<rect x="72" y="{ky - 22:.0f}" width="6" height="28" fill="{RED}"/>
<text x="90" y="{ky:.0f}" font-family="Inter" font-weight="700" font-size="22" letter-spacing="4" fill="{CYAN}">{kicker}</text>
{chr(10).join(text)}
<rect x="0" y="{H - 8}" width="{W}" height="8" fill="{RED}"/>
<image xlink:href="{data_uri(logo, 'image/svg+xml')}" x="72" y="{H - 104}" width="184" height="49"/>
<text x="{W - 72}" y="{H - 66}" text-anchor="end" font-family="Inter" font-weight="600" font-size="22" fill="{CBLUE}">{html.escape(date)}  ·  blog.digitalsmith.ch</text>
</svg>'''

def main():
    force = '--force' in sys.argv
    posts = sorted(f for f in os.listdir(os.path.join(ROOT, '_posts')) if f.endswith(('.md', '.markdown', '.html')))
    outdir = os.path.join(ROOT, 'assets', 'heroes'); os.makedirs(outdir, exist_ok=True)
    logo = os.path.join(BRAND, WORDMARK)
    if not os.path.isfile(logo): sys.exit(f'wordmark not found: {logo} (set BRAND_DIR)')
    made = 0
    for f in posts:
        src = os.path.join(ROOT, '_posts', f)
        slug = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', os.path.splitext(f)[0])
        out = os.path.join(outdir, slug + '.jpg')
        meta = front_matter(src)
        if not meta.get('title'): print(f'skip {f}: no title'); continue
        bg = find_bg(str(meta.get('hero_bg') or DEFAULT_BG))
        newest = max(os.path.getmtime(p) for p in (src, bg, logo, os.path.abspath(__file__)))
        if not force and os.path.isfile(out) and os.path.getmtime(out) >= newest:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            bgj, svg, png = (os.path.join(tmp, n) for n in ('bg.jpg', 'hero.svg', 'hero.png'))
            subprocess.run(['convert', bg + '[0]', '-resize', f'{W}x{H}^', '-gravity', 'center', '-extent', f'{W}x{H}', '-quality', '90', bgj], check=True)
            open(svg, 'w', encoding='utf-8').write(build_svg(meta, bgj, logo))
            subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H), '-o', png, svg], check=True)
            subprocess.run(['convert', png, '-strip', '-interlace', 'Plane', '-quality', '84', out], check=True)
        made += 1
        print(f'hero: assets/heroes/{slug}.jpg  ({os.path.getsize(out) // 1024} KB)')
    print(f'{made} hero(es) generated, {len(posts)} post(s)')

if __name__ == '__main__':
    main()
