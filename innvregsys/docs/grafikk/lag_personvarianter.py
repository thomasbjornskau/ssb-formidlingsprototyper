"""Lager personvarianter.html: fire varianter av ikonparet (arbeidssted + person) for seks yrker.
Henter dagens ikoner fra den bygde siden med Playwright og strekikoner fra lucide-static 0.468.0 (ISC).
Bruk: python lag_personvarianter.py <sti til lucide-static/icons>. Arbeidsark for valg, ikke del av prototypen."""
import json, pathlib, sys, re
from playwright.sync_api import sync_playwright
M = pathlib.Path(__file__).resolve().parent
LUC = pathlib.Path(sys.argv[1])
def luc(n, size=48):
    t = (LUC / f"{n}.svg").read_text()
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    return re.sub(r'width="24"\s+height="24"', f'width="{size}" height="{size}"', t).replace('stroke-width="2"', 'stroke-width="1.6"')
YRKER = [("911","Renholdere","spray-can","building-2"),("532","Pleiemedarbeidere","hand-heart","hospital"),
         ("711","Bygningsarbeidere","hard-hat","construction"),("512","Kokker","chef-hat","cooking-pot"),
         ("522","Butikkselgere","shopping-basket","store"),("833","Lastebil-, buss- og trikkeførere","bus","truck")]
idx = (M.parent.parent / "index.html").as_uri()
naa = {}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1300,"height":900}); pg.goto(idx)
    for mode in ("andel","antall"):
        pg.click(f"#b-{mode}")
        for k, *_ in YRKER:
            el = pg.query_selector(f'.row[data-k="{k}"] .ic')
            if el: naa[k] = el.inner_html()
    b.close()
def sted_naa(k): return re.findall(r"<svg.*?</svg>", naa[k], flags=re.S)[0].replace('class=""','width="62" height="62"')
def pers_naa(k): return re.findall(r"<svg.*?</svg>", naa[k], flags=re.S)[1].replace('class="p"','width="40" height="40"')
V = [("P1 Dagens","fylt sted, fylt egen person", lambda k,y,s: sted_naa(k)+pers_naa(k)),
     ("P2 Strekperson","fylt sted, Lucide «user»", lambda k,y,s: sted_naa(k)+luc("user",40)),
     ("P3 Yrkessymbol","fylt sted, Lucide-symbol for yrket", lambda k,y,s: sted_naa(k)+luc(y,40)),
     ("P4 Alt i strek","Lucide sted og yrkessymbol", lambda k,y,s: luc(s,56)+luc(y,40))]
hd = "".join(f"<th>{n}<br><span>{b}</span></th>" for n,b,_ in V)
rows = "".join(f"<tr><td class='y'>{navn}</td>"+"".join(f"<td><div class='ic'>{f(k,y,s)}</div></td>" for _,_,f in V)+"</tr>" for k,navn,y,s in YRKER)
html = f'''<!doctype html><html lang="nb"><meta charset="utf-8"><title>Personikoner</title><style>
body{{margin:0;width:1920px;height:1080px;background:#fff;color:#162327;font:15px "Open Sans",sans-serif;padding:32px 56px;box-sizing:border-box}}
h1{{font-size:30px;margin:0 0 4px}} p{{margin:0 0 16px;color:#5b6c70;font-size:16px;max-width:1400px}}
table{{border-collapse:collapse}} th{{text-align:left;padding:4px 60px 10px 0;border-bottom:1px solid #a9b5b7;font-size:17px}} th span{{font-weight:400;color:#5b6c70;font-size:14px}}
td{{padding:12px 60px 12px 0;border-bottom:1px solid #d9dfe0}} td.y{{font-weight:600;font-size:17px;width:320px}}
.ic{{display:flex;gap:10px;align-items:center;color:#274247}}
</style><h1>Personikonet: fire varianter</h1>
<p>Arbeidssted til venstre, person eller yrkessymbol til høyre, i den størrelsen de har i 16:9-visningen. Strekikonene er fra Lucide (ISC-lisens, fri bruk), med strek 1,6. Arbeidsark for valg, ikke del av prototypen.</p>
<table><tr><th></th>{hd}</tr>{rows}</table></html>'''
(M / "personvarianter.html").write_text(html, encoding="utf8")
