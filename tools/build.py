"""Build index.html: Córdoba pencil-on-old-paper background (bg/*), 3D paper cards,
official brand logos (Simple Icons, CC0, tools/icons/*.svg).

Run from G:\\averroes-links:  python -I tools/build.py
Background art: node tools/bg/render.mjs  (source tools/bg/cordoba.html)
"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
icons = root / "tools" / "icons"

WA = "https://chat.whatsapp.com/H23juL0mz7h5ZT0T7tiBpY"
IG = "https://www.instagram.com/averroes.dakwah/"
YT = "https://www.youtube.com/@averroes.official"
TT = "https://www.tiktok.com/@averroes.dakwah"
TH = "https://www.threads.com/@averroes.dakwah"
VIDEO = "https://youtu.be/BGe7XM9vu5A"
TUBE = "https://averroes-dakwah.github.io/averroes-tube/"
BELAJAR = "https://averroes-dakwah.github.io/"


def d(name):
    return re.search(r' d="([^"]+)"', (icons / f"{name}.svg").read_text(encoding="utf-8")).group(1)


A_PATH = "M30 0 200 -1760H797L964 0H631L606 -284H394L372 0ZM419 -565H579L502 -1460H486Z"
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24"><path d="{d(k)}"/></symbol>'
    for k in ["whatsapp", "instagram", "youtube", "tiktok", "threads"]) + "</svg>"


def use(k):
    return f'<svg viewBox="0 0 24 24"><use href="#i-{k}"/></svg>'


TIKTOK = ('<svg viewBox="0 0 24 24"><use href="#i-tiktok" x="-.7" y="-.5" fill="#25F4EE"/>'
          '<use href="#i-tiktok" x=".7" y=".5" fill="#FE2C55"/><use href="#i-tiktok" fill="#fff"/></svg>')
AMARK = (f'<svg viewBox="0 0 1000 1000"><path transform="translate(291.6 780) scale(.3182)" fill="#EEEAE1" d="{A_PATH}"/>'
         '<circle cx="660.2" cy="741.4" r="38.6" fill="#E63B2E"/></svg>')
BMARK = ('<svg viewBox="0 0 64 64"><text x="32" y="45" font-family="Georgia,serif" font-size="38" '
         'font-weight="700" text-anchor="middle" fill="#2a1d14">A</text></svg>')
GO = '<svg class="go" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M9 6l6 6-6 6"/></svg>'


def card(href, tile, svg, title, sub, cls=""):
    klass = f"link {cls}".strip()
    return (f'    <li><a class="{klass}" href="{href}" target="_blank" rel="noopener">'
            f'\n      <span class="ico {tile}">{svg}</span>'
            f'\n      <span class="txt"><strong>{title}</strong><span>{sub}</span></span>'
            f'\n      {GO}\n    </a></li>')


def section(label, cards):
    return f'  <h2><span>{label}</span></h2>\n  <ul class="links">\n' + "\n".join(cards) + "\n  </ul>"


socials = "\n".join(
    f'      <a class="coin s-{k}" href="{h}" target="_blank" rel="noopener" aria-label="{lab}">{svg}</a>'
    for k, h, lab, svg in [
        ("whatsapp", WA, "Grup WhatsApp Averroes", use("whatsapp")),
        ("instagram", IG, "Instagram @averroes.dakwah", use("instagram")),
        ("youtube", YT, "YouTube @averroes.official", use("youtube")),
        ("tiktok", TT, "TikTok @averroes.dakwah", use("tiktok")),
        ("threads", TH, "Threads @averroes.dakwah", use("threads")),
    ])

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1000 1000'%3E%3Crect width='1000' height='1000' rx='200' fill='%23111'/%3E"
           "%3Cpath transform='translate(291.6 780) scale(.3182)' fill='%23EEEAE1' d='" + A_PATH + "'/%3E%3Ccircle cx='660.2' cy='741.4' r='38.6' fill='%23E63B2E'/%3E%3C/svg%3E")

NOISE = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E"
         "%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .35 0 0 0 0 .24 0 0 0 0 .12 0 0 0 .55 0'/%3E"
         "%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")

CSS = """
:root{
  --ink:#2b1d12; --ink2:#6b5238; --paper:#f6ecd6; --paper2:#ecdcba; --line:rgba(78,50,32,.32);
  --accent:#E63B2E; --terra:#b0432c; color-scheme:light;
  --slab:0 1px 0 #dcc697,0 2px 0 #d3bb88,0 3px 0 #c9af7a,0 4px 0 #bfa36d,0 5px 0 #b39760,0 6px 1px rgba(60,35,15,.35),0 16px 24px -10px rgba(60,35,15,.6);
  --slab-press:0 1px 0 #d3bb88,0 2px 1px rgba(60,35,15,.35),0 6px 10px -6px rgba(60,35,15,.5);
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;background:#e6d5b3;overflow-x:clip}
body{margin:0;min-height:100vh;color:var(--ink);overflow-x:hidden;
  font:400 15px/1.45 Inter,"Segoe UI",system-ui,-apple-system,sans-serif;-webkit-font-smoothing:antialiased}

/* ---- Córdoba scene: three pencil layers, parallax ---- */
.scene{position:fixed;inset:-24px;z-index:-1;pointer-events:none;overflow:hidden;isolation:isolate}
.scene>div{position:absolute;inset:0;background-size:cover;background-position:center bottom;background-repeat:no-repeat;will-change:transform}
.sc-base{background-image:url(bg/p-base.jpg)}
.sc-front{background-image:url(bg/p-front.webp);mix-blend-mode:multiply}
.sc-top{background-image:url(bg/p-top.webp);background-position:center top;mix-blend-mode:multiply}
@media (min-aspect-ratio:1/1){
  .sc-base{background-image:url(bg/l-base.jpg)}
  .sc-front{background-image:url(bg/l-front.webp)}
  .sc-top{background-image:url(bg/l-top.webp)}
}

.wrap{max-width:520px;margin:0 auto;padding:118px 16px 0;perspective:1000px}
@media (min-aspect-ratio:1/1){.wrap{padding-top:150px}}

/* ---- header ---- */
header{text-align:center;margin-bottom:22px;position:relative;isolation:isolate}
header::before{content:"";position:absolute;left:50%;top:58%;width:min(560px,100vw);height:125%;transform:translate(-50%,-50%);z-index:-1;
  background:radial-gradient(closest-side,rgba(246,236,214,.95),rgba(246,236,214,.82) 55%,rgba(246,236,214,0))}
.mark{width:100px;height:100px;margin:0 auto 22px;border-radius:26px;background:#111;display:block;position:relative;
  box-shadow:0 1px 0 #2a2a2a,0 2px 0 #262626,0 3px 0 #222,0 4px 0 #1d1d1d,0 5px 0 #191919,0 6px 0 #151515,0 7px 0 #111,0 8px 2px rgba(0,0,0,.4),0 22px 28px -10px rgba(50,25,5,.65),
    inset 0 2px 0 rgba(255,255,255,.14);
  transform:rotateX(14deg) rotateY(-12deg);transform-style:preserve-3d;animation:float 7s ease-in-out infinite}
.mark::after{content:"";position:absolute;inset:0;border-radius:inherit;background:linear-gradient(155deg,rgba(255,255,255,.22),rgba(255,255,255,0) 42%)}
.mark svg{display:block;width:100%;height:100%;filter:drop-shadow(2px 3px 0 #000) drop-shadow(1px 1px 0 #000)}
@keyframes float{0%,100%{transform:rotateX(14deg) rotateY(-12deg) translateY(0)}50%{transform:rotateX(6deg) rotateY(12deg) translateY(-6px)}}
h1{font:400 46px/1 Anton,Impact,"Arial Narrow",sans-serif;letter-spacing:1px;margin:0;text-transform:uppercase;color:var(--ink);
  text-shadow:1px 1px 0 #c1543a,2px 2px 0 #a8402a,3px 3px 0 #8c3421,5px 6px 8px rgba(60,30,10,.35)}
h1 .dot{color:var(--accent)}
.tag{margin:14px 0 0;color:var(--ink2);font-size:15px}
.tag b{color:var(--ink);font-weight:600}
.socials{display:flex;justify-content:center;gap:12px;margin-top:20px;flex-wrap:wrap}
.coin{width:46px;height:46px;border-radius:50%;display:grid;place-items:center;border:1px solid var(--line);
  background:radial-gradient(circle at 35% 28%,#fffaf0,#efe1c3 62%,#e2cfa6);box-shadow:var(--slab);
  transition:transform .18s,box-shadow .18s}
.coin svg{width:21px;height:21px;fill:currentColor;filter:drop-shadow(0 1px 0 rgba(255,255,255,.7))}
.coin:hover{transform:translateY(-3px)}
.coin:active{transform:translateY(4px);box-shadow:var(--slab-press)}
.s-whatsapp{color:#1faa52}.s-instagram{color:#d6249f}.s-youtube{color:#FF0000}.s-tiktok{color:#111}.s-threads{color:#111}

/* ---- section labels: masking tape ---- */
h2{margin:28px 2px 12px;display:flex;align-items:center;gap:12px}
h2 span{font:400 13px/1 Anton,Impact,sans-serif;letter-spacing:1.8px;text-transform:uppercase;color:var(--ink);
  background:rgba(236,214,160,.92);padding:7px 12px 6px;transform:rotate(-2deg);
  box-shadow:0 1px 2px rgba(60,35,15,.3),inset 0 0 0 1px rgba(255,255,255,.25);
  -webkit-mask:linear-gradient(90deg,transparent 0 2px,#000 2px calc(100% - 2px),transparent calc(100% - 2px));}
h2::after{content:"";flex:1;height:2px;background:repeating-linear-gradient(90deg,rgba(78,50,32,.45) 0 9px,transparent 9px 13px);border-radius:2px}

/* ---- 3D paper cards ---- */
.links{list-style:none;margin:0;padding:0;display:grid;gap:14px}
.link{position:relative;display:flex;align-items:center;gap:14px;padding:14px 16px;min-height:76px;border-radius:16px;
  color:inherit;text-decoration:none;border:1px solid var(--line);
  background:linear-gradient(180deg,#faf2e1,#efe1c2);box-shadow:var(--slab);
  outline:1px solid rgba(78,50,32,.16);outline-offset:-6px;
  transform:perspective(900px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg)) translateY(var(--ty,0px));
  transform-style:preserve-3d;transition:transform .2s ease,box-shadow .2s ease}
.link::before{content:"";position:absolute;inset:0;border-radius:inherit;background:url("NOISE");opacity:.5;mix-blend-mode:multiply;pointer-events:none}
.link:hover{--ty:-3px}
.link:active{--ty:4px;box-shadow:var(--slab-press)}
.link:focus-visible,.coin:focus-visible,.share:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.txt{flex:1;min-width:0;transform:translateZ(14px)}
.txt strong{display:block;font-weight:600;font-size:15.5px;line-height:1.25}
.txt span{display:block;color:var(--ink2);font-size:13px;margin-top:2px}
.go{flex:none;color:var(--ink2);width:18px;height:18px;transform:translateZ(20px)}
.txt .badge{display:inline-block;margin:0 0 0 6px;font:600 10.5px/1 Inter,sans-serif;letter-spacing:.4px;text-transform:uppercase;
  color:#fff;background:var(--accent);border-radius:99px;padding:4px 7px 3px;vertical-align:2px;box-shadow:0 2px 0 #9e2219}
.link.wa{background:linear-gradient(180deg,#2c8f5c,#1f7a4d);border-color:#16613b;color:#fff;outline-color:rgba(255,255,255,.18);
  box-shadow:0 1px 0 #1b6e44,0 2px 0 #18653e,0 3px 0 #155c38,0 4px 0 #125332,0 5px 0 #0f4a2c,0 6px 1px rgba(10,40,20,.4),0 16px 24px -10px rgba(10,50,25,.6)}
.link.wa .txt span,.link.wa .go{color:rgba(255,255,255,.85)}

/* ---- 3D app-icon tiles with the official logos ---- */
.ico{flex:none;position:relative;width:48px;height:48px;border-radius:13px;display:grid;place-items:center;color:#fff;
  transform:translateZ(26px);--edge:rgba(0,0,0,.45);
  box-shadow:inset 0 2px 0 rgba(255,255,255,.4),inset 0 -3px 0 rgba(0,0,0,.18),0 1px 0 var(--edge),0 2px 0 var(--edge),0 3px 0 var(--edge),0 7px 10px -3px rgba(40,20,5,.55)}
.ico::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;
  background:linear-gradient(160deg,rgba(255,255,255,.5),rgba(255,255,255,0) 44%,rgba(0,0,0,.1))}
.ico svg{width:25px;height:25px;fill:currentColor;filter:drop-shadow(0 1.5px 0 rgba(0,0,0,.3))}
.ico.wa{background:#25D366;--edge:#128C4B}
.ico.ig{background:radial-gradient(circle at 30% 107%,#fdf497 0%,#fdf497 5%,#fd5949 45%,#d6249f 60%,#285AEB 90%);--edge:#7a2a86}
.ico.yt{background:#fff;color:#FF0000;--edge:#cdbf9f}
.ico.yt svg{width:30px;height:30px;filter:drop-shadow(0 1.5px 0 rgba(120,0,0,.35))}
.ico.tt,.ico.th{background:#111;--edge:#000}
.ico.av{background:#111;--edge:#000}
.ico.bc{background:#d9845a;--edge:#9c5232}
.ico.av svg,.ico.bc svg{width:100%;height:100%}

/* ---- footer ---- */
footer{margin-top:34px;padding-bottom:40vh;text-align:center;color:var(--ink2);font-size:13px}
@media (min-aspect-ratio:1/1){footer{padding-bottom:30vh}}
.share{font:inherit;color:var(--ink);border:1px solid var(--line);border-radius:99px;padding:10px 18px;cursor:pointer;
  display:inline-flex;align-items:center;gap:8px;background:linear-gradient(180deg,#faf2e1,#efe1c2);box-shadow:var(--slab);
  transition:transform .18s,box-shadow .18s}
.share:hover{transform:translateY(-3px)}
.share:active{transform:translateY(4px);box-shadow:var(--slab-press)}
.share svg{width:16px;height:16px}
.credit{display:inline-block;margin:16px 0 0;padding:6px 12px;border-radius:99px;background:rgba(246,236,214,.85);font-size:12.5px}
footer p{margin:10px 0 0}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
""".replace("NOISE", NOISE)

JS = """
(() => {
  const yr = document.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();
  const share = document.getElementById('share'), label = document.getElementById('share-label');
  share.addEventListener('click', async () => {
    const url = location.href.split('#')[0];
    try {
      if (navigator.share) { await navigator.share({ title: 'Averroes · Semua Link', url }); return; }
      await navigator.clipboard.writeText(url); label.textContent = 'Link tersalin ✓';
    } catch (e) { if (e && e.name === 'AbortError') return; label.textContent = url; }
    setTimeout(() => { label.textContent = 'Bagikan halaman ini'; }, 2200);
  });
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  /* parallax: the arcade drifts up with the page, the bridge rises in front of the skyline */
  const top = document.querySelector('.sc-top'), front = document.querySelector('.sc-front'), base = document.querySelector('.sc-base');
  let mx = 0, my = 0, tx = 0, ty = 0, raf = 0;
  const draw = () => {
    raf = 0; tx += (mx - tx) * 0.12; ty += (my - ty) * 0.12;
    const max = Math.max(1, document.documentElement.scrollHeight - innerHeight), s = scrollY, p = Math.min(1, s / max);
    top.style.transform = `translate3d(${tx * 10}px, ${-s * 0.35 + ty * 6}px, 0)`;
    front.style.transform = `translate3d(${tx * 16}px, ${(1 - p) * 46 + ty * 8}px, 0)`;
    base.style.transform = `translate3d(${tx * 5}px, ${(1 - p) * 14 + ty * 3}px, 0)`;
    if (Math.abs(mx - tx) > 0.002 || Math.abs(my - ty) > 0.002) raf = requestAnimationFrame(draw);
  };
  const kick = () => { if (!raf) raf = requestAnimationFrame(draw); };
  addEventListener('scroll', kick, { passive: true }); addEventListener('resize', kick);
  addEventListener('pointermove', (e) => { mx = e.clientX / innerWidth - 0.5; my = e.clientY / innerHeight - 0.5; kick(); }, { passive: true });
  addEventListener('deviceorientation', (e) => { if (e.gamma == null) return; mx = Math.max(-1, Math.min(1, e.gamma / 30)) * 0.5; my = Math.max(-1, Math.min(1, (e.beta - 45) / 30)) * 0.5; kick(); });
  kick();

  /* cards tilt toward the pointer */
  if (matchMedia('(hover: hover)').matches) document.querySelectorAll('.link').forEach((el) => {
    el.addEventListener('pointermove', (e) => {
      const r = el.getBoundingClientRect(), px = (e.clientX - r.left) / r.width - 0.5, py = (e.clientY - r.top) / r.height - 0.5;
      el.style.setProperty('--ry', (px * 9).toFixed(2) + 'deg'); el.style.setProperty('--rx', (-py * 9).toFixed(2) + 'deg');
    });
    el.addEventListener('pointerleave', () => { el.style.removeProperty('--ry'); el.style.removeProperty('--rx'); });
  });
})();
"""

html = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Averroes · Semua Link</title>
<meta name="description" content="Semua link Averroes di satu tempat: grup WhatsApp, Instagram, YouTube, TikTok, Threads, video Ngulik AI Agent, Averroes Tube, dan Belajar Claude.">
<meta property="og:type" content="website">
<meta property="og:title" content="Averroes · Semua Link">
<meta property="og:description" content="AI membantu, ustadz memastikan. Semua link Averroes di satu tempat.">
<meta property="og:url" content="https://averroes-dakwah.github.io/links/">
<meta property="og:image" content="https://averroes-dakwah.github.io/links/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#e6d5b3">
<meta name="color-scheme" content="light">
<link rel="icon" href="{FAVICON}">
<link rel="preload" as="image" href="bg/p-base.jpg" media="(max-aspect-ratio: 1/1)">
<link rel="preload" as="image" href="bg/l-base.jpg" media="(min-aspect-ratio: 1/1)">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
{SPRITE}
<div class="scene" aria-hidden="true"><div class="sc-base"></div><div class="sc-front"></div><div class="sc-top"></div></div>
<main class="wrap">
  <header>
    <span class="mark" aria-hidden="true">{AMARK}</span>
    <h1>Averroes<span class="dot">.</span></h1>
    <p class="tag"><b>AI membantu, ustadz memastikan.</b><br>Belajar dan ngulik AI dengan adab dan ilmu.</p>
    <nav class="socials" aria-label="Media sosial">
{socials}
    </nav>
  </header>

{section("Gabung komunitas", [card(WA, "wa", use("whatsapp"), "Grup WhatsApp Averroes", "Info kajian, link Zoom, dan tanya jawab", "wa")])}

{section("Ikuti kami", [
    card(IG, "ig", use("instagram"), "Instagram", "@averroes.dakwah"),
    card(YT, "yt", use("youtube"), "YouTube", "@averroes.official · subscribe"),
    card(TT, "tt", TIKTOK, "TikTok", "@averroes.dakwah"),
    card(TH, "th", use("threads"), "Threads", "@averroes.dakwah · ngobrol santai"),
])}

{section("Tonton", [
    card(VIDEO, "yt", use("youtube"), "Halal Gak Sih Pakai AI?", "Ngulik AI Agent · video lengkap 65 menit"),
    card(TUBE, "av", AMARK, "Averroes Tube", "30 klip pendek 1–2 menit, pilih per pemateri"),
])}

{section("Belajar", [card(BELAJAR, "bc", BMARK, 'Belajar Claude <span class="badge">Gratis</span>', "39 video belajar AI dari nol, 3 musim")])}

  <footer>
    <button class="share" type="button" id="share">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>
      <span id="share-label">Bagikan halaman ini</span>
    </button>
    <p class="credit">Latar: Cordoba, kota Ibnu Rusyd</p>
    <p>© <span id="yr">2026</span> Averroes</p>
  </footer>
</main>
<script>{JS}</script>
</body>
</html>
"""
(root / "index.html").write_text(html, encoding="utf-8", newline="\n")
print("ok", len(html))
