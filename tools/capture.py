"""Screenshot and measurement harness for index.html.

Usage: ~/.venvs/pw/bin/python tools/capture.py OUTDIR
Writes full-page captures at 1440x900 and 390x844 for both demo states,
grayscale copies, viewport-height tiles for reading at native size, and
metrics.json with the scripted checks used by the screenshot tests.
"""
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PAGE = (ROOT / "index.html").as_uri()
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/shots")
OUT.mkdir(parents=True, exist_ok=True)
VIEWS = {"desktop": (1440, 900), "phone": (390, 844)}

MEASURE_JS = r"""
() => {
  const lines = (el) => {
    // count characters per rendered line using per-character rects
    const out = []; const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let cur = null, count = 0, n;
    while ((n = walker.nextNode())) {
      for (let i = 0; i < n.length; i++) {
        const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1);
        const rect = r.getClientRects()[0]; if (!rect) continue;
        const top = Math.round(rect.top);
        if (cur === null || Math.abs(top - cur) > 4) { if (cur !== null) out.push(count); cur = top; count = 0; }
        count++;
      }
    }
    if (cur !== null) out.push(count);
    return out;
  };
  const full = (arr) => arr.length > 1 ? arr.slice(0, -1) : [];
  const sel = {
    abstract: '.abstract p:not(.label)', erachange: '.erachange', entry: '.entry > div > p',
    body: 'p.body', judge: '.judge p', boundary: '.boundary', caption: '.caption, figcaption',
    qp: '.qs p .qp', demojudge: '#demo-judge'
  };
  const measure = {};
  for (const [k, s] of Object.entries(sel)) {
    let all = [];
    document.querySelectorAll(s).forEach(e => { all = all.concat(full(lines(e))); });
    measure[k] = all.length ? {min: Math.min(...all), max: Math.max(...all), n: all.length,
      over75: all.filter(x => x > 75).length, under55: all.filter(x => x < 55).length,
      over48: all.filter(x => x > 48).length, under30: all.filter(x => x < 30).length} : null;
  }
  const x = (s) => { const e = document.querySelector(s); return e ? Math.round(e.getBoundingClientRect().left) : null; };
  const edges = {h1: x('h1'), definition: x('.definition'), abstract: x('.abstract'), contents: x('.contents'),
    eraHeading: [...document.querySelectorAll('h3.era-t')].map(e => Math.round(e.getBoundingClientRect().left)),
    secHeading: [...document.querySelectorAll('h2.sec')].map(e => Math.round(e.getBoundingClientRect().left))};
  const contents = [...document.querySelectorAll('nav.contents a')].map(a => {
    const t = document.querySelector(a.getAttribute('href'));
    const h = t ? (t.matches('h2,h3') ? t : t.querySelector('h2,h3')) : null;
    return {label: a.textContent.trim(), heading: h ? h.textContent.trim() : null};
  });
  const contentsMismatch = contents.filter(c => c.label !== c.heading);
  // citations
  const ids = new Set([...document.querySelectorAll('[id]')].map(e => e.id));
  const brokenHrefs = [...document.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href').slice(1)).filter(h => h && !ids.has(h));
  const cits = [...document.querySelectorAll('sup.cit')].map(s => ({id: s.id, src: s.querySelector('a').getAttribute('href').slice(1)}));
  const rets = {};
  document.querySelectorAll('ol.sources li').forEach(li => { rets[li.id] = [...li.querySelectorAll('.ret a')].map(a => a.getAttribute('href').slice(1)); });
  const bidi = [];
  for (const c of cits) { if (!(rets[c.src] || []).includes(c.id)) bidi.push('missing return ' + c.id); }
  for (const [src, list] of Object.entries(rets)) for (const r of list) { const c = cits.find(c => c.id === r); if (!c || c.src !== src) bidi.push('bad return ' + src + ' -> ' + r); }
  const retLabels = {};
  document.querySelectorAll('ol.sources li').forEach(li => { const ls = [...li.querySelectorAll('.ret a')].map(a => a.textContent.trim()); const d = ls.filter((l, i) => ls.indexOf(l) !== i); if (d.length) retLabels[li.id] = d; });
  // accent usage: any element whose computed color, border or decoration uses the accent
  const accent = 'rgb(134, 61, 40)'; const accentEls = [];
  document.querySelectorAll('*').forEach(e => { const cs = getComputedStyle(e);
    for (const p of ['color','borderTopColor','outlineColor','backgroundColor']) if (cs[p] === accent && (p !== 'outlineColor' || cs.outlineStyle !== 'none')) accentEls.push(e.tagName + '.' + e.className + ':' + p);
    if (cs.textDecorationColor === accent && cs.textDecorationLine !== 'none') accentEls.push(e.tagName + '.' + e.className + ':underline:' + e.textContent.trim()); });
  const ov = document.documentElement.scrollWidth - document.documentElement.clientWidth;
  const clipped = [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && (r.right > document.documentElement.clientWidth + 0.5 || r.left < -0.5); }).map(e => e.tagName + '.' + e.className).slice(0, 20);
  const fonts = new Set([...document.querySelectorAll('body *')].map(e => getComputedStyle(e).fontFamily));
  const next = document.querySelector('#history').getBoundingClientRect().top + window.scrollY;
  return {measure, edges, contentsMismatch, brokenHrefs, bidi, dupReturnLabels: retLabels, citations: cits.length,
    sources: Object.keys(rets).length, accentEls, overflowX: ov, clipped, fonts: [...fonts], historyY: Math.round(next),
    height: document.documentElement.scrollHeight};
}
"""

def tiles(path, h, prefix):
    im = Image.open(path)
    W, H = im.size
    for i, y in enumerate(range(0, H, h)):
        im.crop((0, y, W, min(H, y + h))).save(OUT / f"{prefix}-tile{i:02d}.png")

def main():
    html = (ROOT / "index.html").read_text()
    text = re.sub(r"<style.*?</style>|<script.*?</script>", "", html, flags=re.S)
    visible = re.sub(r"<[^>]+>", " ", text)
    static = {
        "emdash": html.count("\u2014"), "endash": html.count("\u2013"),
        "banned": {t: len(re.findall(t, html, flags=re.I)) for t in ["Mert", "Turna", "Paper 2", "CORVUS", "post-training", "stale-toolcall", "Derya"]},
        "jev_mentions": len(re.findall("Jev", visible)),
    }
    results = {"static": static}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, (w, h) in VIEWS.items():
            pg = b.new_page(viewport={"width": w, "height": h})
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(PAGE); pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / f"{name}-first-screen.png"))
            for state in ["before", "after"]:
                pg.check(f'input[name="rev"][value="{state}"]', force=True); pg.wait_for_timeout(100)
                f = OUT / f"{name}-{state}.png"
                pg.screenshot(path=str(f), full_page=True)
                ImageOps.grayscale(Image.open(f)).save(OUT / f"{name}-{state}-gray.png")
                m = pg.evaluate(MEASURE_JS); m["consoleErrors"] = list(errs)
                results[f"{name}-{state}"] = m
                tiles(f, h, f"{name}-{state}")
            pg.close()
        b.close()
    d = results
    for v in VIEWS:
        d[f"{v}-shift"] = d[f"{v}-after"]["historyY"] - d[f"{v}-before"]["historyY"]
    (OUT / "metrics.json").write_text(json.dumps(results, indent=1))
    print(json.dumps(results, indent=1)[:6000])

main()
