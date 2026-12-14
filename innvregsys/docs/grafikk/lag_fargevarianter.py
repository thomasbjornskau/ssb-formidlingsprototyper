"""Lager fargevarianter.html: tre fargevalg for verdensregion, på de ti yrkene i antall-utvalget. Arbeidsark for valg."""
import json, pathlib
M = pathlib.Path(__file__).resolve().parent
D = json.load(open(M.parent.parent / "build" / "innvregsys.json"))
REG = {"UA":"Norden","UB":"Vest-Europa","UCA":"Nye EU-land","UCB":"Europa ellers","2":"Afrika","400":"Asia","600sm":"Latin-Amerika","UD":"Nord-Am., Oseania"}
F = {
 "F1 Én farge": ("ingen ekstra koding", {k: "#5763a6" for k in REG}),
 "F2 Åtte farger": ("fast farge per region", {"UA":"#8fb8c9","UB":"#3f6fa0","UCA":"#c775a7","UCB":"#a3136c","2":"#c78800","400":"#00824d","600sm":"#6e5a9b","UD":"#a9b5b7"}),
 "F3 To farger": ("SSBs todelte landgruppe", {**{k:"#c775a7" for k in ("UA","UB","UCA","UD")}, **{k:"#5763a6" for k in ("UCB","2","400","600sm")}}),
}
mx = max(g["n"] for r in D["yrker"].values() for g in r["regioner"])
def sirkler(r, f):
    o = []
    for i, g in enumerate(r["regioner"][:3]):
        R = max(3, (g["n"]/mx) ** .5 * 18); cx = 34 + i*74
        o.append(f'<circle cx="{cx}" cy="22" r="{R:.1f}" fill="{f[g["kode"]]}"/><text x="{cx}" y="56" font-size="12" text-anchor="middle">{REG[g["kode"]]}</text>')
    return f'<svg width="230" height="60">{"".join(o)}</svg>'
hd = "".join(f"<th>{n}<br><span>{b}</span></th>" for n, (b, _) in F.items())
rows = "".join(f'<tr><td class="y">{D["yrker"][k]["navn"]}</td>' + "".join(f"<td>{sirkler(D['yrker'][k], f)}</td>" for _, (_, f) in F.items()) + "</tr>" for k in D["antall"])
html = f'''<!doctype html><html lang="nb"><meta charset="utf-8"><title>Fargevarianter region</title><style>
body{{margin:0;width:1920px;height:1080px;background:#fff;color:#162327;font:15px "Open Sans",sans-serif;padding:32px 56px;box-sizing:border-box}}
h1{{font-size:30px;margin:0 0 4px}} p{{margin:0 0 14px;color:#5b6c70;font-size:16px}}
table{{border-collapse:collapse}} th{{text-align:left;padding:4px 40px 8px 0;border-bottom:1px solid #a9b5b7;font-size:16px}} th span{{font-weight:400;color:#5b6c70;font-size:13px}}
td{{padding:2px 40px 2px 0;border-bottom:1px solid #d9dfe0}} td.y{{font-weight:600;width:330px}} svg text{{font-family:"Open Sans",sans-serif;fill:#162327}}
</style><h1>Farge på verdensregion: tre varianter</h1><p>De ti yrkene i antall-utvalget, tre største regioner. Tall fra SSB, tabell 12554, 4. kvartal 2025. Arbeidsark for valg, ikke del av prototypen.</p>
<table><tr><th></th>{hd}</tr>{rows}</table></html>'''
(M / "fargevarianter.html").write_text(html, encoding="utf8")
