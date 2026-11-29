"""Render the profile banners in the blog's Evergreen design system.

Every banner is the headline "Keep software shipping." with a line under it:
a grey dashed part that stops at a hollow dot (upstream moves on), then a green
part that keeps going to a filled dot (the release still ships). There is no
small text: X and LinkedIn show these images at about half of their width on a
desktop and at a quarter on a phone, so small labels become unreadable. The X
bio and the LinkedIn About carry the project names. The GitHub profile README
uses a text heading instead of an image.
Colours and fonts come from shenxianpeng/blog (assets/css/schemes/evergreen.css,
DESIGN.md): Geist for type.

    pip install playwright   # uses a local Chromium; fonts load from Google Fonts
    python3 assets/brand/gen_banners.py            # writes next to this script
    python3 assets/brand/gen_banners.py out-dir    # or into another directory
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
OUT.mkdir(parents=True, exist_ok=True)

HEADLINE = "Keep software shipping."

THEMES = {
    "dark": dict(bg="#111914", ink="#F2F3EF", accent="#4FB88A", muted="rgba(242,243,239,.28)",
                 dot="rgba(242,243,239,.055)"),
    "light": dict(bg="#F2F3EF", ink="#0D120F", accent="#1D6A4B", muted="rgba(13,18,15,.28)",
                  dot="rgba(13,18,15,.06)"),
}

# Where the grey (upstream) part of the line stops, as a share of the line's width.
UPSTREAM_STOPS = 0.44


def page(w, h, t, body):
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400..800&display=swap">
<style>
html,body{{margin:0;padding:0}}
body{{width:{w}px;height:{h}px;overflow:hidden;position:relative;background:{t['bg']};
  background-image:radial-gradient({t['dot']} 1.4px,transparent 1.6px);background-size:32px 32px;background-position:16px 16px}}
.h{{font-family:Geist,system-ui,sans-serif;font-weight:700;letter-spacing:-0.045em}}
</style></head><body>
{body}
</body></html>"""


def headline(t, size):
    """The headline with the line under it, as wide as the headline.

    Dot size, line weight and spacing scale with the type: 18 px dots, a 3 px
    line and a 34 px gap at 112 px.
    """
    d = round(size * 0.16)
    gap = round(size * 0.3)
    stroke = max(2, round(size / 37))
    stop = f"{UPSTREAM_STOPS * 100:.0f}%"
    mid = (d - stroke) / 2
    return f'''<div style="display:inline-flex;flex-direction:column;gap:{gap}px">
    <div class="h" style="font-size:{size}px;line-height:1;color:{t['ink']};white-space:nowrap">{HEADLINE}</div>
    <div style="position:relative;height:{d}px">
      <div style="position:absolute;left:0;width:{stop};top:{mid}px;border-top:{stroke}px dashed {t['muted']}"></div>
      <div style="position:absolute;left:{stop};top:0;width:{d}px;height:{d}px;border-radius:50%;box-sizing:border-box;border:{stroke}px solid {t['muted']};background:{t['bg']}"></div>
      <div style="position:absolute;left:calc({stop} + {d}px);right:{d}px;top:{mid}px;height:{stroke}px;background:{t['accent']}"></div>
      <div style="position:absolute;right:0;top:0;width:{d}px;height:{d}px;border-radius:50%;background:{t['accent']}"></div>
    </div>
  </div>'''


def x_header():
    """X and Bluesky header (both 3:1), right-aligned: the avatar covers the bottom-left corner (x < 375, y > 333).

    X shows it about 600 px wide on a desktop and 390 px on a phone.
    """
    t = THEMES["dark"]
    w, h = 1500, 500
    body = f'<div style="position:absolute;right:110px;top:165px">{headline(t, 112)}</div>'
    return w, h, page(w, h, t, body)


def linkedin():
    """LinkedIn background, right-aligned: the photo covers the left side (x < 347).

    LinkedIn shows it about 804 px wide on a desktop and 390 px on a phone.
    """
    t = THEMES["dark"]
    w, h = 1584, 396
    body = f'<div style="position:absolute;right:110px;top:120px">{headline(t, 100)}</div>'
    return w, h, page(w, h, t, body)


def youtube():
    """YouTube channel art: only the centre 1546x423 shows on every device, so the headline (about 1,380 px wide at 128 px) sits there."""
    t = THEMES["dark"]
    w, h = 2560, 1440
    body = ('<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">'
            f'{headline(t, 128)}</div>')
    return w, h, page(w, h, t, body)


def generic(theme):
    """General banner for the blog, slides and the like, centred."""
    t = THEMES[theme]
    w, h = 1920, 480
    body = ('<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">'
            f'{headline(t, 128)}</div>')
    return w, h, page(w, h, t, body)


JOBS = {
    "x-1500x500.png": x_header(),
    "linkedin-1584x396.png": linkedin(),
    "youtube-2560x1440.png": youtube(),
    "generic-1920x480.png": generic("dark"),
    "generic-light-1920x480.png": generic("light"),
}

FONTS = ["700 112px Geist"]

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, (w, h, html) in JOBS.items():
            pg = browser.new_page(viewport={"width": w, "height": h})
            pg.set_content(html, wait_until="networkidle")
            pg.evaluate("fs => Promise.all(fs.map(f => document.fonts.load(f))).then(() => document.fonts.ready)", FONTS)
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / name), clip={"x": 0, "y": 0, "width": w, "height": h})
            pg.close()
            print("wrote", OUT / name)
        browser.close()
