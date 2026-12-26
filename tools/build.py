"""Build index.html for the Averroes link page.

Direction (unslop/AUDIT.md): a manuscript page from the library of Córdoba. Cream paper,
brown-black ink, section names rubricated in red (the red of the dot in the "A." mark).
One moment: the pencil drawing of the Mezquita arches at the head of the page.
Design Read: link-in-bio page for Indonesian Muslim AI learners, manuscript-page language,
dial ENERGY 1 / RHYTHM 1 / MOTION 1.

Run from G:\\averroes-links:  python -I tools/build.py
Hero art: node tools/bg/render.mjs p,l  then python -I tools/hero.py

Self-updating rows: the page lives on the same origin as Belajar Claude (/belajar-claude/data.js) and Averroes Tube
(/averroes-tube/data.js), so its script reads both at load time and rewrites the counts and the
"Baru: <newest season>" row. A new video or season on those sites shows here without a rebuild.
The numbers baked into the HTML below are only the fallback, read from the local copies at build time.
Only a brand-new link (new site, channel, product) needs an edit here.
"""
import json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
icons = root / "tools" / "icons"

WA = "https://chat.whatsapp.com/H23juL0mz7h5ZT0T7tiBpY"
IG = "https://www.instagram.com/averroes.dakwah/"
YT = "https://www.youtube.com/@averroes.official"
TT = "https://www.tiktok.com/@averroes.dakwah"
TH = "https://www.threads.com/@averroes.dakwah"
VIDEO = "https://youtu.be/BGe7XM9vu5A"
PODCAST = "https://youtu.be/Ujvto5epbZc"
PODCAST3 = "https://youtu.be/UWg3js9cfms"
TUBE = "https://averroes.id/averroes-tube/"
BELAJAR = "https://averroes.id/belajar-claude/"
MODUL = "modul/"


def load(path):
    """Array inside a data.js file (`const SEASONS = [...]` / `window.CLIPS=[...]`)."""
    s = pathlib.Path(path).read_text(encoding="utf-8")
    return json.loads(s[s.index("["):s.rindex("]") + 1])


SEASONS = load(r"G:\averroes\averroes-belajar-claude\belajar-claude\data.js")
CLIPS = load(r"G:\averroes\averroes-tube\data.js")
# The same wording is produced by the page script (JS below), keep the two in step.
BELAJAR_META = f"{sum(len(s['eps']) for s in SEASONS)} video belajar AI dari nol, gratis"
NEW_TITLE = f"Baru: {SEASONS[-1]['name']}"
NEW_META = f"Musim {len(SEASONS)}, {len(SEASONS[-1]['eps'])} video"
NEW_HREF = f"{BELAJAR}#musim-{len(SEASONS)}"
TUBE_META = f"{sum(1 for c in CLIPS if not c.get('arsip'))} klip pendek, bisa dipilih per pemateri"


def d(name):
    return re.search(r' d="([^"]+)"', (icons / f"{name}.svg").read_text(encoding="utf-8")).group(1)


A_PATH = "M30 0 200 -1760H797L964 0H631L606 -284H394L372 0ZM419 -565H579L502 -1460H486Z"
# Official platform marks (Simple Icons, CC0), drawn in the text colour, not their brand colours:
# the page keeps one accent (rubric red) and the shapes alone are recognisable.
SYMBOLS = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24"><path d="{d(k)}"/></symbol>'
                  for k in ["whatsapp", "instagram", "youtube", "tiktok", "threads"])
SYMBOLS += (f'<symbol id="i-averroes" viewBox="230 190 580 580"><path transform="translate(291.6 780) scale(.3182)" d="{A_PATH}"/>'
            '<circle cx="660.2" cy="741.4" r="38.6"/></symbol>'
            '<symbol id="i-book" viewBox="0 0 24 24"><path d="M5 3.5A2.5 2.5 0 0 1 7.5 1H20v17H7.5a1.5 1.5 0 0 0 0 3H20v2H7.5A2.5 2.5 0 0 1 5 20.5z"/></symbol>')
SPRITE = f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{SYMBOLS}</svg>'
CHEVRON = '<svg class="go" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'


def ico(k):
    return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-{k}"/></svg>'


def row(href, icon, title, meta, rid=None):
    i = f' id="{rid}"' if rid else ""
    return (f'      <li><a class="row"{i} href="{href}" target="_blank" rel="noopener">{ico(icon)}'
            f'<span class="txt"><span class="t">{title}</span><span class="m">{meta}</span></span>{CHEVRON}</a></li>')


def section(sid, label, rows):
    return (f'    <section aria-labelledby="{sid}">\n      <h2 id="{sid}">{label}</h2>\n'
            f'      <ul class="list">\n' + "\n".join(rows) + '\n      </ul>\n    </section>')


FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1000 1000'%3E%3Crect width='1000' height='1000' rx='200' fill='%23111'/%3E"
           "%3Cpath transform='translate(291.6 780) scale(.3182)' fill='%23EEEAE1' d='" + A_PATH + "'/%3E%3Ccircle cx='660.2' cy='741.4' r='38.6' fill='%23E63B2E'/%3E%3C/svg%3E")

CSS = """
/* Type: Literata, a book face made for long reading, fits the manuscript world; Anton only for the
   AVERROES wordmark, which is the existing brand lettering.
   One warm neutral ramp tinted toward the paper of the drawing, one accent (rubric red).
   Contrast checked: primary 13.9, secondary 6.7, muted 5.2, red 5.9 on the page colour. */
:root{
  --page:#efe7d7; --card:#f9f5ec; --raised:#f0e8d8; --line:rgba(31,27,22,.1);
  --ink:#1f1b16; --ink-2:#574d41; --ink-3:#685d50; --rubric:#9b3420; --mark-dot:#E63B2E;
  --r-control:10px; --r-card:14px;
  --ease:cubic-bezier(.2,.7,.2,1); color-scheme:light;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;background:var(--page)}
body{margin:0;color:var(--ink);background:var(--page);
  font:400 16px/1.5 Literata,Georgia,"Times New Roman",serif;-webkit-font-smoothing:antialiased;font-optical-sizing:auto}
a{color:inherit}

/* the one moment: the Mezquita arches, fading into the paper of the page */
.hero{margin:0}
.hero img{display:block;width:100%;height:auto;max-height:340px;object-fit:cover;object-position:center top;
  -webkit-mask-image:linear-gradient(#000 55%,transparent);mask-image:linear-gradient(#000 55%,transparent)}
.hero figcaption{max-width:480px;margin:-28px auto 0;padding:0 16px;position:relative;font-size:13px;color:var(--ink-3)}

.wrap{max-width:480px;margin:0 auto;padding:0 16px 48px}
.brand{display:flex;align-items:center;gap:16px;margin-top:32px}
.mark{flex:none;width:64px;height:64px;border-radius:var(--r-card);background:#111}
.brand h1{margin:0;font:400 36px/1 Anton,Impact,"Arial Narrow",sans-serif;letter-spacing:.5px;text-transform:uppercase}
.brand h1 span{color:var(--mark-dot)}
.brand p{margin:8px 0 0;font-size:16px;line-height:1.4;color:var(--ink-2)}

.primary{display:flex;align-items:center;justify-content:center;gap:12px;margin-top:32px;min-height:52px;padding:12px 20px;
  border-radius:var(--r-control);background:var(--ink);color:var(--card);text-decoration:none;font-weight:500;
  transition:background-color .15s var(--ease),transform .1s var(--ease)}
.primary svg{width:20px;height:20px;fill:currentColor;flex:none}
.primary:hover{background:#3a332b}
.primary:active{transform:scale(.99)}
.primary-note{margin:8px 0 0;text-align:center;font-size:14px;color:var(--ink-2)}

section{margin-top:40px}
h2{margin:0 0 8px 4px;font-size:15px;font-weight:500;color:var(--rubric)}
.list{list-style:none;margin:0;padding:0;background:var(--card);border:1px solid var(--line);border-radius:var(--r-card);overflow:hidden}
.list li+li{border-top:1px solid var(--line)}
.row{display:flex;align-items:center;gap:12px;min-height:64px;padding:12px 16px;text-decoration:none;
  transition:background-color .15s var(--ease)}
.row:hover{background:var(--raised)}
.row:active{background:#e8dfcc}
.ico{flex:none;width:20px;height:20px;fill:var(--ink-2)}
.txt{flex:1;min-width:0}
.t{display:block;font-weight:500;line-height:1.3}
.m{display:block;margin-top:2px;font-size:14px;line-height:1.35;color:var(--ink-2)}
.go{flex:none;width:16px;height:16px;fill:none;stroke:var(--ink-3);stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}

footer{margin-top:40px;display:flex;align-items:center;justify-content:space-between;gap:12px;font-size:14px;color:var(--ink-3)}
.share{font:inherit;font-size:14px;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:var(--r-control);
  min-height:44px;padding:8px 16px;cursor:pointer;transition:background-color .15s var(--ease)}
.share:hover{background:var(--raised)}
.share:active{transform:scale(.99)}
.primary:focus-visible,.row:focus-visible,.share:focus-visible{outline:2px solid var(--rubric);outline-offset:2px}
.row:focus-visible{outline-offset:-2px}
@media (min-width:720px){
  .hero img{max-height:none}
  .hero figcaption{margin-top:-20px}
  .brand{margin-top:24px}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

JS = """
(() => {
  const yr = document.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();
  const btn = document.getElementById('share'); const label = btn.textContent;
  btn.addEventListener('click', async () => {
    const url = location.href.split('#')[0];
    try {
      if (navigator.share) { await navigator.share({ title: 'Averroes', url }); return; }
      await navigator.clipboard.writeText(url); btn.textContent = 'Link tersalin';
    } catch (e) { if (e && e.name === 'AbortError') return; btn.textContent = 'Gagal menyalin, salin dari address bar'; }
    setTimeout(() => { btn.textContent = label; }, 2400);
  });

  // Live counts from the sibling sites on this origin; the baked-in text stays if a fetch fails.
  const live = async (u) => { const r = await fetch(u, { cache: 'no-cache' }); if (!r.ok) throw r.status;
    const s = await r.text(); return JSON.parse(s.slice(s.indexOf('['), s.lastIndexOf(']') + 1)); };
  const put = (id, t, m, href) => { const a = document.getElementById(id); if (!a) return;
    if (t) a.querySelector('.t').textContent = t; if (m) a.querySelector('.m').textContent = m; if (href) a.href = href; };
  live('/belajar-claude/data.js').then((S) => {
    const n = S.length, last = S[n - 1];
    put('r-belajar', null, `${S.reduce((k, s) => k + s.eps.length, 0)} video belajar AI dari nol, gratis`);
    put('r-baru', `Baru: ${last.name}`, `Musim ${n}, ${last.eps.length} video`, `${BELAJAR}#musim-${n}`);
  }).catch(() => {});
  live('/averroes-tube/data.js').then((C) => put('r-tube', null, `${C.filter((c) => !c.arsip).length} klip pendek, bisa dipilih per pemateri`)).catch(() => {});
})();
""".replace("${BELAJAR}", BELAJAR)

html = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Averroes · Semua link</title>
<meta name="description" content="Semua link Averroes di satu tempat: grup WhatsApp, Instagram, YouTube, TikTok, Threads, podcast dan video Ngulik AI Agent, Averroes Tube, dan Belajar Claude.">
<meta property="og:type" content="website">
<meta property="og:title" content="Averroes · Semua link">
<meta property="og:description" content="AI membantu, ustadz memastikan. Grup WhatsApp, sosial media, video Ngulik AI Agent, dan kelas Belajar Claude.">
<meta property="og:url" content="https://averroes.id/links/">
<meta property="og:image" content="https://averroes.id/links/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#efe7d7">
<meta name="color-scheme" content="light">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Literata:opsz,wght@7..72,400;7..72,500&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
{SPRITE}
<figure class="hero">
  <picture>
    <source media="(min-width: 720px)" srcset="bg/hero-l.webp" width="1600" height="310">
    <img src="bg/hero-p.webp" width="900" height="595" fetchpriority="high"
      alt="Lengkung bergaris merah dan krem di dalam Masjid Cordoba, digambar dengan pensil warna">
  </picture>
  <figcaption>Lengkung Masjid Cordoba, kota kelahiran Ibnu Rusyd</figcaption>
</figure>
<main class="wrap">
  <div class="brand">
    <svg class="mark" viewBox="0 0 1000 1000" role="img" aria-label="Logo Averroes"><path transform="translate(291.6 780) scale(.3182)" fill="#EEEAE1" d="{A_PATH}"/><circle cx="660.2" cy="741.4" r="38.6" fill="#E63B2E"/></svg>
    <div>
      <h1>Averroes<span>.</span></h1>
      <p>AI membantu, ustadz memastikan</p>
    </div>
  </div>

  <a class="primary" href="{WA}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-whatsapp"/></svg>Gabung grup WhatsApp</a>
  <p class="primary-note">Info kajian, link Zoom, dan tanya jawab</p>

{section("s-ikuti", "Ikuti", [
    row(IG, "instagram", "Instagram", "@averroes.dakwah"),
    row(YT, "youtube", "YouTube", "@averroes.official"),
    row(TT, "tiktok", "TikTok", "@averroes.dakwah"),
    row(TH, "threads", "Threads", "@averroes.dakwah"),
])}

{section("s-tonton", "Tonton", [
    row(PODCAST3, "youtube", "Umur 50 bisa pakai AI agent, kamu kapan?", "Podcast Averroes Eps 03, video lengkap 99 menit"),
    row(PODCAST, "youtube", "Ustadz, bos kopi & kreator ngobrolin AI", "Podcast Averroes, video lengkap 86 menit"),
    row(VIDEO, "youtube", "Halal gak sih pakai AI?", "Ngulik AI Agent, video lengkap 65 menit"),
    row(TUBE, "averroes", "Averroes Tube", TUBE_META, "r-tube"),
])}

{section("s-belajar", "Belajar", [
    row(NEW_HREF, "book", NEW_TITLE, NEW_META, "r-baru"),
    row(BELAJAR, "book", "Belajar Claude", BELAJAR_META, "r-belajar"),
    row(MODUL, "book", "Modul Kelas AI Agent", "6 pertemuan, baca langsung atau unduh PDF"),
])}

  <footer>
    <span>© <span id="yr">2026</span> Averroes</span>
    <button class="share" type="button" id="share">Bagikan halaman ini</button>
  </footer>
</main>
<script>{JS}</script>
</body>
</html>
"""
(root / "index.html").write_text(html, encoding="utf-8", newline="\n")
print("ok", len(html))
