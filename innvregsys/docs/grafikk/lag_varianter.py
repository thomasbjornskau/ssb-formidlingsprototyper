"""Lager varianter.html: tre måter å vise land og kjønn på, for fire eksempelyrker. Arbeidsark for valg, ikke del av prototypen."""
import json, pathlib
M = pathlib.Path(__file__).resolve().parent
D = json.load(open(M.parent.parent / "build" / "innvregsys.json"))
REG = {"UA":"Norden","UB":"Vest-Europa","UCA":"Nye EU-land","UCB":"Europa ellers","2":"Afrika","400":"Asia","600sm":"Latin-Amerika","UD":"Nord-Amerika, Oseania"}
pct = lambda x: f"{x*100:.0f}".replace(".", ",")
fmt = lambda n: f"{n:,}".replace(",", " ")
maxreg = max(g["n"] for r in D["yrker"].values() for g in r["regioner"])
def L1(r):
    out = []
    for i, g in enumerate(r["regioner"][:3]):
        R = max(3, (g["n"]/maxreg) ** .5 * 22); cx = 36 + i*78
        out.append(f'<circle cx="{cx}" cy="26" r="{R:.1f}" fill="#5763a6"/><text x="{cx}" y="64" font-size="13" text-anchor="middle">{REG[g["kode"]]}</text>')
    return f'<svg width="250" height="70">{"".join(out)}</svg>'
def L2(r):
    rows = []
    for i, g in enumerate(r["regioner"][:3]):
        w = g["andel"]*160; y = 6+i*22
        rows.append(f'<text x="0" y="{y+12}" font-size="13">{REG[g["kode"]]}</text><rect x="96" y="{y+2}" width="{w:.1f}" height="12" fill="#5763a6"/><text x="{100+w:.1f}" y="{y+12}" font-size="13" font-weight="600">{pct(g["andel"])} %</text>')
    return f'<svg width="290" height="72">{"".join(rows)}</svg>'
def L3(r):
    a, b = r["regioner"][:2]
    return f'<div style="font-size:15px;line-height:1.35"><b>{pct(a["andel"])} %</b> fra {REG[a["kode"]]}<br><b>{pct(b["andel"])} %</b> fra {REG[b["kode"]]}</div>'
def kv(r): return r["kvinner"]/(r["kvinner"]+r["menn"]), r["kvinner_alle"]/(r["kvinner_alle"]+r["menn_alle"])
def K1(r):
    k, ka = kv(r); w = 160
    return f'<svg width="170" height="40"><rect y="4" width="{k*w:.1f}" height="14" fill="#c78800"/><rect x="{k*w:.1f}" y="4" width="{(1-k)*w:.1f}" height="14" fill="#1d9de2"/><line x1="{ka*w:.1f}" x2="{ka*w:.1f}" y1="0" y2="22" stroke="#162327" stroke-width="2"/><text y="37" font-size="13">{pct(k)} % kvinner</text></svg>'
def K2(r):
    k, ka = kv(r); w = 160; x = lambda v: 5+v*w
    return (f'<svg width="190" height="44"><line x1="5" x2="{5+w}" y1="16" y2="16" stroke="#d9dfe0" stroke-width="2"/>'
            f'<line x1="{x(.5)}" x2="{x(.5)}" y1="11" y2="21" stroke="#d9dfe0"/>'
            f'<line x1="{x(ka):.1f}" x2="{x(ka):.1f}" y1="6" y2="26" stroke="#5b6c70" stroke-width="2"/>'
            f'<circle cx="{x(k):.1f}" cy="16" r="7" fill="#c78800"/><text x="{x(k):.1f}" y="41" font-size="13" text-anchor="middle">{pct(k)} %</text>'
            f'<text x="0" y="41" font-size="10" fill="#5b6c70">0</text><text x="{w+8}" y="41" font-size="10" fill="#5b6c70" text-anchor="end">100</text></svg>')
P = '<circle cx="40" cy="20" r="13" fill="{c}"/><path d="M16 74.33V54a16 16 0 0 1 16-16h16a16 16 0 0 1 16 16v20.33z" fill="{c}"/>'
def K3(r):
    k, _ = kv(r)
    ik = lambda c: f'<svg viewBox="0 0 80 80" width="30" height="30">{P.format(c=c)}</svg>'
    return f'<div style="display:flex;gap:14px;align-items:end;font-size:18px;font-weight:600">{ik("#c78800")}<span>{pct(k)} %</span>{ik("#1d9de2")}<span>{pct(1-k)} %</span></div>'
eks = ["911", "532", "711", "512"]
def tab(tittel, varianter):
    hd = "".join(f'<th>{n}<br><span>{b}</span></th>' for n, b, _ in varianter)
    body = "".join(f'<tr><td class="y">{D["yrker"][k]["navn"]}</td>' + "".join(f"<td>{f(D['yrker'][k])}</td>" for _, _, f in varianter) + "</tr>" for k in eks)
    return f'<h2>{tittel}</h2><table><tr><th></th>{hd}</tr>{body}</table>'
html = f'''<!doctype html><html lang="nb"><meta charset="utf-8"><title>Varianter land og kjønn</title><style>
body{{margin:0;width:1920px;height:1080px;background:#fff;color:#162327;font:15px "Open Sans",sans-serif;padding:36px 56px;box-sizing:border-box}}
h1{{font-size:30px;margin:0 0 4px}} p{{margin:0 0 18px;color:#5b6c70;font-size:16px}} h2{{font-size:20px;margin:18px 0 6px}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:0 56px}}
table{{border-collapse:collapse;width:100%}} th{{text-align:left;font-size:15px;padding:6px 10px 8px 0;border-bottom:1px solid #a9b5b7;vertical-align:bottom}} th span{{font-weight:400;color:#5b6c70;font-size:13px}}
td{{padding:10px 12px 10px 0;border-bottom:1px solid #d9dfe0;vertical-align:middle}} td.y{{font-weight:600;width:170px}} svg text{{font-family:"Open Sans",sans-serif;fill:#162327}}
</style><h1>Land og kjønn: tre varianter hver</h1><p>Samme fire yrker i alle varianter. Tall fra SSB, tabell 12554, 4. kvartal 2025. Arbeidsark for valg, ikke del av prototypen.</p>
<div class="g"><div>{tab("Flest fra", [("L1 Sirkler", "dagens: areal etter antall", L1), ("L2 Rangerte stolper", "andel av innvandrerne i yrket", L2), ("L3 Tekst", "to største, i prosent", L3)])}</div>
<div>{tab("Kvinner og menn blant innvandrerne", [("K1 Delt stolpe", "dagens: strek = alle i yrket", K1), ("K2 Prikk på skala", "prikk = innvandrere, strek = alle", K2), ("K3 Personikoner", "prosent per kjønn", K3)])}</div></div></html>'''
(M / "varianter.html").write_text(html, encoding="utf8")
