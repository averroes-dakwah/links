"""Rebuild the <body> of index.html with official brand logos (Simple Icons, CC0).

Run: python -I tools/build_icons.py   (from G:\\averroes-links)
Icon SVGs live in tools/icons/*.svg (simple-icons@13.21.0).
"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
icons = root / "tools" / "icons"
html = (root / "index.html").read_text(encoding="utf-8")

def d(name):
    return re.search(r' d="([^"]+)"', (icons / f"{name}.svg").read_text(encoding="utf-8")).group(1)

A_PATH = "M30 0 200 -1760H797L964 0H631L606 -284H394L372 0ZM419 -565H579L502 -1460H486Z"
sprite = "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24"><path d="{d(k)}"/></symbol>'
    for k in ["whatsapp", "instagram", "youtube", "tiktok", "threads"]
)
sprite = f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{sprite}</svg>'

def use(k):
    return f'<svg viewBox="0 0 24 24"><use href="#i-{k}"/></svg>'

TIKTOK = ('<svg viewBox="0 0 24 24"><use href="#i-tiktok" x="-.7" y="-.5" fill="#25F4EE"/>'
          '<use href="#i-tiktok" x=".7" y=".5" fill="#FE2C55"/><use href="#i-tiktok" fill="#fff"/></svg>')
AVERROES = (f'<svg viewBox="0 0 1000 1000"><path transform="translate(291.6 780) scale(.3182)" fill="#EEEAE1" d="{A_PATH}"/>'
            '<circle cx="660.2" cy="741.4" r="38.6" fill="#E63B2E"/></svg>')
BELAJAR = ('<svg viewBox="0 0 64 64"><text x="32" y="45" font-family="Georgia,serif" font-size="38" '
           'font-weight="700" text-anchor="middle" fill="#2a1d14">A</text></svg>')
GO = '<svg class="go" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 6l6 6-6 6"/></svg>'

def card(href, tile_cls, tile_svg, title, sub, extra_cls=""):
    cls = f"link {extra_cls}".strip()
    return (f'    <li><a class="{cls}" href="{href}" target="_blank" rel="noopener">\n'
            f'      <span class="ico {tile_cls}">{tile_svg}</span>\n'
            f'      <span class="txt"><strong>{title}</strong><span>{sub}</span></span>\n'
            f'      {GO}\n    </a></li>')

WA = "https://chat.whatsapp.com/H23juL0mz7h5ZT0T7tiBpY"
IG = "https://www.instagram.com/averroes.dakwah/"
YT = "https://www.youtube.com/@averroes.official"
TT = "https://www.tiktok.com/@averroes.dakwah"
TH = "https://www.threads.com/@averroes.dakwah"

socials = "\n".join(
    f'      <a class="s-{k}" href="{h}" target="_blank" rel="noopener" aria-label="{lab}">{use(k)}</a>'
    for k, h, lab in [
        ("whatsapp", WA, "Grup WhatsApp Averroes"),
        ("instagram", IG, "Instagram @averroes.dakwah"),
        ("youtube", YT, "YouTube @averroes.official"),
        ("tiktok", TT, "TikTok @averroes.dakwah"),
        ("threads", TH, "Threads @averroes.dakwah"),
    ]
)

body = f"""<body>
{sprite}
<main class="wrap">
  <header>
    <span class="mark" aria-hidden="true">
      <svg viewBox="0 0 1000 1000"><path class="a" transform="translate(291.6 780) scale(.3182)" d="{A_PATH}"/><circle class="dot" cx="660.2" cy="741.4" r="38.6"/></svg>
    </span>
    <h1>Averroes<span class="dot">.</span></h1>
    <p class="tag"><b>AI membantu, ustadz memastikan.</b><br>Belajar dan ngulik AI dengan adab dan ilmu.</p>
    <nav class="socials" aria-label="Media sosial">
{socials}
    </nav>
  </header>

  <h2>Gabung komunitas</h2>
  <ul class="links">
{card(WA, "wa", use("whatsapp"), "Grup WhatsApp Averroes", "Info kajian, link Zoom, dan tanya jawab", "wa")}
  </ul>

  <h2>Ikuti kami</h2>
  <ul class="links">
{card(IG, "ig", use("instagram"), "Instagram", "@averroes.dakwah")}
{card(YT, "yt", use("youtube"), "YouTube", "@averroes.official · subscribe")}
{card(TT, "tt", TIKTOK, "TikTok", "@averroes.dakwah")}
{card(TH, "th", use("threads"), "Threads", "@averroes.dakwah · ngobrol santai")}
  </ul>

  <h2>Tonton</h2>
  <ul class="links">
{card("https://youtu.be/BGe7XM9vu5A", "yt", use("youtube"), "Halal Gak Sih Pakai AI?", "Ngulik AI Agent · video lengkap 65 menit")}
{card("https://averroes-dakwah.github.io/averroes-tube/", "av", AVERROES, "Averroes Tube", "30 klip pendek 1–2 menit, pilih per pemateri")}
  </ul>

  <h2>Belajar</h2>
  <ul class="links">
{card("https://averroes-dakwah.github.io/", "bc", BELAJAR, 'Belajar Claude <span class="badge">Gratis</span>', "39 video belajar AI dari nol, 3 musim")}
  </ul>

  <footer>"""

CSS = """
/* brand tiles: official logos (Simple Icons, CC0) in official colours */
.ico svg{fill:currentColor}
.ico.wa{background:#25D366;color:#fff}
.ico.ig{background:radial-gradient(circle at 30% 107%,#fdf497 0%,#fdf497 5%,#fd5949 45%,#d6249f 60%,#285AEB 90%);color:#fff}
.ico.yt{background:#fff;color:#FF0000;box-shadow:inset 0 0 0 1px rgba(17,17,17,.1)}
.ico.yt svg{width:28px;height:28px}
.ico.tt,.ico.th{background:#000;color:#fff}
.ico.av{background:#111}
.ico.av svg,.ico.bc svg{width:100%;height:100%}
.ico.bc{background:#d9845a}
.ico.tt,.ico.th,.ico.av{box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}
.link.wa .ico.wa{background:#25D366}
.socials svg{fill:currentColor}
.socials a.s-whatsapp:hover{color:#25D366;border-color:#25D366}
.socials a.s-instagram:hover{color:#d6249f;border-color:#d6249f}
.socials a.s-youtube:hover{color:#FF0000;border-color:#FF0000}
"""

start = html.index("<body>")
end = html.index("  <footer>")
html = html[:start] + body + html[end + len("  <footer>"):]
marker = "/* brand tiles"
if marker in html:
    html = html[:html.index(marker)] + html[html.index("@media (prefers-reduced-motion"):]
html = html.replace("@media (prefers-reduced-motion", CSS.lstrip("\n") + "@media (prefers-reduced-motion", 1)
(root / "index.html").write_text(html, encoding="utf-8", newline="\n")
print("ok", len(html))
