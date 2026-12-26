# Builds modul/index.html: a reader for the Kelas AI Agent module pages (modul/pN/NN.webp)
# plus PDF downloads (modul/pdf/). Run: python -I tools/modul.py
import pathlib, html, json

root = pathlib.Path(__file__).resolve().parent.parent
mod = root / "modul"

S = [
    ("Akal Dulu, Baru Agent", "Logika: memecah pekerjaan besar"),
    ("Niat Dulu, Baru Perintah", "Instruksi yang jelas dengan rumus N.I.A.T"),
    ("Bayangkan Dulu, Baru Titipkan", "Imajinasi: membayangkan asisten"),
    ("Coba Dulu, Baru Andalkan", "Praktik agent pertama: tugas nyata"),
    ("Periksa Dulu, Baru Sebarkan", "Tabayyun: memeriksa hasil AI"),
    ("Rakit Dulu, Baru Wisuda", "Membangun asisten pribadi"),
]

def mb(p):
    return f"{p.stat().st_size / 1e6:.1f}".replace(".", ",") + " MB"

sessions = []
for i, (title, sub) in enumerate(S, 1):
    pages = sorted((mod / f"p{i}").glob("*.webp"))
    pdf = mod / "pdf" / f"modul-pertemuan-{i}.pdf"
    sessions.append(dict(n=i, title=title, sub=sub, pages=[p.name for p in pages], pdf=pdf.name, size=mb(pdf)))
full = mod / "pdf" / "modul-kelas-ai-agent-lengkap.pdf"
total = sum(len(s["pages"]) for s in sessions)

CHEV = '<svg class="go" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg>'
DL = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m0 0l-5-5m5 5l5-5M5 20h14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'

rows = "\n".join(
    f'<li><a class="row" href="#p{s["n"]}"><span class="num">{s["n"]:02d}</span>'
    f'<span class="tx"><span class="t">{html.escape(s["title"])}</span>'
    f'<span class="m">{html.escape(s["sub"])} · {len(s["pages"])} halaman</span></span>{CHEV}</a></li>'
    for s in sessions)

CSS = """
:root{--page:#efe7d7;--card:#f9f5ec;--raised:#f0e8d8;--line:rgba(31,27,22,.1);--ink:#1f1b16;--ink-2:#574d41;--ink-3:#685d50;
--rubric:#9b3420;--r-control:10px;--r-card:14px;color-scheme:light}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;background:var(--page)}
body{margin:0;color:var(--ink);background:var(--page);font:400 16px/1.5 Literata,Georgia,"Times New Roman",serif;-webkit-font-smoothing:antialiased}
a{color:inherit}
.wrap{max-width:480px;margin:0 auto;padding:24px 16px 48px}
.back{display:inline-flex;align-items:center;gap:6px;min-height:44px;font-size:15px;color:var(--ink-2);text-decoration:none}
.back:hover{color:var(--ink)}
h1{margin:8px 0 0;font:400 34px/1.05 Anton,Impact,"Arial Narrow",sans-serif;letter-spacing:.3px;text-transform:uppercase}
.lead{margin:10px 0 28px;color:var(--ink-2)}
h2{margin:0 0 8px 4px;font-size:15px;font-weight:500;color:var(--rubric)}
section+section{margin-top:28px}
.list{list-style:none;margin:0;padding:0;background:var(--card);border:1px solid var(--line);border-radius:var(--r-card);overflow:hidden}
.list li+li{border-top:1px solid var(--line)}
.row{display:flex;align-items:center;gap:14px;min-height:64px;padding:12px 16px;text-decoration:none;transition:background-color .15s}
.row:hover{background:var(--raised)}
.num{flex:none;width:28px;font:400 20px/1 Anton,Impact,sans-serif;color:var(--rubric)}
.tx{flex:1;min-width:0}
.t{display:block;font-weight:500;line-height:1.3}
.m{display:block;margin-top:2px;font-size:14px;line-height:1.35;color:var(--ink-2)}
.go{flex:none;width:16px;height:16px;fill:none;stroke:var(--ink-3);stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.ico{flex:none;width:20px;height:20px;color:var(--ink-2)}
.note{margin:16px 4px 0;font-size:14px;color:var(--ink-3)}
/* reader */
.bar{position:sticky;top:0;z-index:2;background:rgba(239,231,215,.96);border-bottom:1px solid var(--line);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.bar-in{max-width:820px;margin:0 auto;padding:4px 12px;display:flex;align-items:center;gap:8px}
.bar .back{flex:none}
.bar-t{flex:1;min-width:0;font-size:14px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:center}
.pdf{flex:none;display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:6px 12px;border:1px solid var(--line);border-radius:var(--r-control);
  background:var(--card);font-size:14px;text-decoration:none}
.pdf:hover{background:var(--raised)}
.pages{max-width:820px;margin:0 auto;padding:12px 8px 8px}
.pages img{display:block;width:100%;height:auto;margin:0 0 12px;border-radius:4px;background:#e7ddca;box-shadow:0 0 0 1px var(--line)}
.next{max-width:820px;margin:0 auto;padding:8px 8px 48px;display:grid;gap:8px}
.next a{display:flex;flex-direction:column;justify-content:center;min-height:56px;padding:10px 16px;border:1px solid var(--line);border-radius:var(--r-card);background:var(--card);text-decoration:none}
.next a:hover{background:var(--raised)}
.next small{font-size:13px;color:var(--ink-3)}
[hidden]{display:none!important}
.row:focus-visible,.pdf:focus-visible,.back:focus-visible,.next a:focus-visible{outline:2px solid var(--rubric);outline-offset:2px}
"""

JS = """
const S = %s;
const home = document.getElementById('home'), rd = document.getElementById('reader');
function show(){
  const m = location.hash.match(/^#p([1-6])$/);
  if(!m){ rd.hidden = true; home.hidden = false; document.title = 'Modul Kelas AI Agent · Averroes'; return; }
  const s = S[+m[1]-1];
  document.getElementById('rt').textContent = s.n.toString().padStart(2,'0') + ' · ' + s.title;
  const pdf = document.getElementById('rpdf'); pdf.href = 'pdf/' + s.pdf; pdf.setAttribute('aria-label', 'Unduh PDF pertemuan ' + s.n + ', ' + s.size);
  document.getElementById('pg').innerHTML = s.pages.map((p,i) =>
    `<img src="p${s.n}/${p}" width="1191" height="1685" ${i<2?'':'loading="lazy"'} decoding="async" alt="Pertemuan ${s.n}, halaman ${i+1} dari ${s.pages.length}">`).join('');
  const nx = S[s.n], pv = S[s.n-2];
  document.getElementById('nx').innerHTML =
    (nx ? `<a href="#p${nx.n}"><small>Pertemuan berikutnya</small>${nx.n.toString().padStart(2,'0')} · ${nx.title}</a>` : '') +
    (pv ? `<a href="#p${pv.n}"><small>Pertemuan sebelumnya</small>${pv.n.toString().padStart(2,'0')} · ${pv.title}</a>` : '') +
    `<a href="#"><small>Kembali</small>Daftar modul</a>`;
  home.hidden = true; rd.hidden = false; document.title = s.title + ' · Modul Kelas AI Agent';
  window.scrollTo(0,0);
}
addEventListener('hashchange', show); show();
""" % json.dumps(sessions, ensure_ascii=False)

page = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Modul Kelas AI Agent · Averroes</title>
<meta name="description" content="Modul Kelas AI Agent Averroes: 6 pertemuan untuk pemula, dari memecah pekerjaan sampai merakit asisten pribadi. Baca langsung atau unduh PDF.">
<meta property="og:type" content="website">
<meta property="og:title" content="Modul Kelas AI Agent · Averroes">
<meta property="og:description" content="6 pertemuan untuk pemula. Baca langsung di HP atau unduh PDF.">
<meta property="og:url" content="https://averroes.id/links/modul/">
<meta property="og:image" content="https://averroes.id/links/og.jpg">
<meta name="theme-color" content="#efe7d7">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Literata:opsz,wght@7..72,400;7..72,500&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<main id="home" class="wrap">
  <a class="back" href="../">← Semua link Averroes</a>
  <h1>Modul Kelas AI Agent</h1>
  <p class="lead">Enam pertemuan untuk pemula, dari memecah pekerjaan sampai merakit asisten pribadi sendiri. Ketuk satu pertemuan untuk membacanya langsung.</p>
  <section>
    <h2>Pertemuan</h2>
    <ul class="list">
{rows}
    </ul>
  </section>
  <section>
    <h2>Unduh</h2>
    <ul class="list">
      <li><a class="row" href="pdf/{full.name}" download>{DL}<span class="tx"><span class="t">Semua modul dalam satu PDF</span><span class="m">{total} halaman · {mb(full)}</span></span>{CHEV}</a></li>
    </ul>
    <p class="note">PDF per pertemuan ada di tombol PDF saat membaca.</p>
  </section>
</main>
<div id="reader" hidden>
  <div class="bar"><div class="bar-in">
    <a class="back" href="#">← Daftar</a>
    <span class="bar-t" id="rt"></span>
    <a class="pdf" id="rpdf" href="#" download>{DL}PDF</a>
  </div></div>
  <div class="pages" id="pg"></div>
  <nav class="next" id="nx" aria-label="Pertemuan lain"></nav>
</div>
<script>{JS}</script>
</body>
</html>
"""
(mod / "index.html").write_text(page, encoding="utf-8")
print("ok", total, "pages", len(page))
