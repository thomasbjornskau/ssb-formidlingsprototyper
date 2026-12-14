"""Lager build/innvregsys.json fra data/raw/12554.json og 11418.json og kontrollerer tallene.

Kjøres av felles/bygg.py. Stopper med feil hvis en kontroll ikke går opp:
- K1  verdensregionene summerer til innvandrere i alt, for hvert valgt yrke (2025)
- K2  kvinner + menn = begge kjønn blant innvandrere, for hvert valgt yrke (2025)
- K3  ingen valgt yrke mangler sysselsatte eller lønn, og ingen statussymbol i de valgte cellene
- K4  innvandrere <= alle sysselsatte for alle år i valgte yrker
- K5  83 kandidatyrker med minst 5 000 sysselsatte i 2025 (talt 14.12.2026); avvik stopper bygget
Bare Pythons standardbibliotek.
"""
import json, itertools, pathlib
M = pathlib.Path(__file__).resolve().parent.parent
R = M / "data"
import sys
def feil(t): sys.exit("Kontroll feilet: " + t)
def flat(path):
    d = json.load(open(R / "raw" / path))
    dims = []
    for k in d["id"]:
        c = d["dimension"][k]["category"]; idx = c["index"]
        codes = sorted(idx, key=lambda x: idx[x]) if isinstance(idx, dict) else idx
        dims.append((k, codes, c["label"]))
    out = {}
    for i, combo in enumerate(itertools.product(*[x[1] for x in dims])):
        out[combo] = (d["value"][i], (d.get("status") or {}).get(str(i)))
    labels = {k: lab for k, _, lab in dims}
    return out, [k for k, _, _ in dims], labels
s, sid, slab = flat("12554.json")
l, lid, llab = flat("11418.json")
years = [str(y) for y in range(2015, 2026)]
regs = ["UA","UB","UCA","UCB","2","400","600sm","UD"]
def S(k, y, lb, t): return s[(k, "15-74", y, lb, "Lonnstakere", t)][0]
yrker = [c for c in slab["Yrke"] if len(c) == 3 and c.isdigit() and c != "000"]
rows = []
for y in yrker:
    tot = S("0", y, "tot", "2025"); inn = S("0", y, "0aa", "2025")
    if tot is None or tot < 5000: continue
    lv, lst = l.get(("01", y, "ALLE", "0", "0", "Manedslonn", "2025"), (None, None))
    rows.append(dict(
        kode=y, navn=slab["Yrke"][y], tot2025=tot,
        serie=[dict(ar=int(t), tot=S("0", y, "tot", t), innv=S("0", y, "0aa", t)) for t in years],
        regioner=sorted([dict(kode=r, navn=slab["Lanbakgrunn"][r], n=S("0", y, r, "2025")) for r in regs], key=lambda x: -x["n"]),
        kvinner=S("2", y, "0aa", "2025"), menn=S("1", y, "0aa", "2025"),
        kvinner_alle=S("2", y, "tot", "2025"), menn_alle=S("1", y, "tot", "2025"),
        lonn=lv, lonn_status=lst, lonn_navn=llab["Yrke"].get(y)))
for r in rows:
    r["andel2025"] = r["serie"][-1]["innv"] / r["tot2025"]
    if sum(x["n"] for x in r["regioner"]) != r["serie"][-1]["innv"]: feil("K1 " + r["kode"])
    if r["kvinner"] + r["menn"] != r["serie"][-1]["innv"]: feil("K2 " + r["kode"])
    for x in r["regioner"]: x["andel"] = x["n"] / r["serie"][-1]["innv"]
topA = sorted(rows, key=lambda r: -r["andel2025"])[:10]
topN = sorted(rows, key=lambda r: -r["serie"][-1]["innv"])[:10]
alle = dict(lonn=l[("01","0-9","ALLE","0","0","Manedslonn","2025")][0],
            serie=[dict(ar=int(t), tot=S("0","0-9","tot",t), innv=S("0","0-9","0aa",t)) for t in years])
keep = {r["kode"]: r for r in topA + topN}
for r in keep.values():
    if r["lonn"] is None or r["lonn_status"]: feil("K3 lønn " + r["kode"])
    if any(x["tot"] is None or x["innv"] is None or x["innv"] > x["tot"] for x in r["serie"]): feil("K4 " + r["kode"])
if len(rows) != 83: feil(f"K5 {len(rows)} kandidater, ventet 83. Sjekk utvalget og oppdater tallet.")
hentet = json.load(open(R / "raw" / "_hentet.json"))["hentet"]
out = dict(alle=alle, andel=[r["kode"] for r in topA], antall=[r["kode"] for r in topN],
           yrker=keep, n_kandidater=len(rows), hentet=hentet)
(M / "build").mkdir(exist_ok=True)
json.dump(out, open(M / "build" / "innvregsys.json", "w"), ensure_ascii=False)
print("kandidater >=5000:", len(rows), " alle yrker andel 2025:", round(alle["serie"][-1]["innv"]/alle["serie"][-1]["tot"]*100,1), "lønn alle:", alle["lonn"])
for nm, lst in (("ANDEL", topA), ("ANTALL", topN)):
    print("\n"+nm)
    for r in lst:
        a15 = r["serie"][0]["innv"]/r["serie"][0]["tot"]*100
        print(f'{r["kode"]} {r["navn"][:42]:42} tot {r["tot2025"]:6} innv {r["serie"][-1]["innv"]:6} {a15:5.1f}→{r["andel2025"]*100:5.1f}  lønn {r["lonn"]}{r["lonn_status"] or ""}  K/M {r["kvinner"]}/{r["menn"]}  {r["regioner"][0]["navn"][:20]}')
