"""Lager build/data.json til nøkkeltallstabellen og kontrollerer tallene.

Kjøres av felles/bygg.py. Stopper med feil hvis en kontroll ikke går opp:
- hver av de 33 variablene i variabler.json har en serie, og seriene har like mange perioder som verdier
- endringstallene regnes på nytt fra seriene (uavrundede verdier) og må stemme med data/endringer.json
- noen publiserte eller håndtelte tall gjenskapes: folkemengde, KPI, byggekostnader, olje, skattetrykk, høyere utdanning
- hver tabell har et oppdateringstidspunkt i data/oppdatert.json, og ingen er nyere enn hentedatoen
- alle relaterte variabler i nettverket finnes

Bruk `python scripts/lag_data.py --skriv-endringer` for å skrive data/endringer.json på nytt fra seriene.

Endringer regnes slik:
- årlige serier: mot forrige år og fem år tidligere
- månedlige og kvartalsvise serier: mot samme måned eller kvartal ett og fem år tidligere
- hittil-i-år-serier: januar–november mot januar–november
- oljeinvesteringer: sum av fire kvartaler mot sum av de fire kvartalene året før, ingen femårsendring
- kullene i videregående og de åtte uregelmessige årene i helseundersøkelsen: mot forrige punkt, kullet fem punkter tilbake
- prosent regnes fra uavrundede verdier, prosentpoeng som differanse, begge rundet til én desimal
"""
import json
import pathlib
import re
import sys

MAPPE = pathlib.Path(__file__).resolve().parent.parent
DATA = MAPPE / "data"
UT = MAPPE / "build" / "data.json"

MND = ["januar", "februar", "mars", "april", "mai", "juni", "juli", "august", "september", "oktober", "november", "desember"]
MND_KORT = ["jan.", "feb.", "mars", "apr.", "mai", "juni", "juli", "aug.", "sep.", "okt.", "nov.", "des."]


def feil(tekst):
    sys.exit(f"Kontroll feilet: {tekst}")


def rund(x, n=1):
    """Rund av slik at 3,85 blir 3,9 og ikke 3,8 på grunn av flyttall."""
    return round(x + (1e-9 if x >= 0 else -1e-9), n)


def tid(p):
    """Periode som desimalt årstall (starten av perioden). Kull 'a-b' brukes med sluttåret."""
    m = re.fullmatch(r"(\d{4})M(\d\d)", p)
    if m:
        return int(m[1]) + (int(m[2]) - 1) / 12
    m = re.fullmatch(r"(\d{4})K([1-4])", p)
    if m:
        return int(m[1]) + (int(m[2]) - 1) / 4
    m = re.fullmatch(r"(\d{4})-(\d{4})", p)
    if m:
        return float(m[2])
    if re.fullmatch(r"\d{4}", p):
        return float(p)
    feil(f"ukjent periodeform: {p}")


def slutt(p):
    """Slutten av perioden, brukt til å sortere Dagbok etter nyeste tall."""
    m = re.fullmatch(r"(\d{4})M(\d\d)", p)
    if m:
        return int(m[1]) + int(m[2]) / 12
    m = re.fullmatch(r"(\d{4})K([1-4])", p)
    if m:
        return int(m[1]) + int(m[2]) / 4
    return tid(p) + (1 if re.fullmatch(r"\d{4}", p) else 0)


def tilsvarende(p, ar_tilbake):
    m = re.fullmatch(r"(\d{4})(.*)", p)
    return f"{int(m[1]) - ar_tilbake}{m[2]}"


def endring(enhet, naa, foer):
    return rund((naa / foer - 1) * 100) if enhet == "%" else rund(naa - foer)


def regn(vid, s, enhet):
    """Gir (verdi, c1, c1_ref, c5, c5_ref) for en serie."""
    per, val = s["periode"], s["verdi"]
    if len(per) != len(val):
        feil(f"{vid}: {len(per)} perioder og {len(val)} verdier")
    if vid == "oljeinv":
        naa, foer = sum(val[-4:]), sum(val[-8:-4])
        return naa, endring(enhet, naa, foer), per[-5], None, None
    if vid in ("vgs", "godhelse"):
        c1 = endring(enhet, val[-1], val[-2])
        if vid == "godhelse":
            return val[-1], c1, per[-2], None, None
        return val[-1], c1, per[-2], endring(enhet, val[-1], val[-6]), per[-6]
    siste = per[-1]
    ut = [val[-1]]
    for ar in (1, 5):
        ref = tilsvarende(siste, ar)
        if ref not in per:
            feil(f"{vid}: mangler {ref} i serien")
        ut += [endring(enhet, val[-1], val[per.index(ref)]), ref]
    return ut[0], ut[1], ut[2], ut[3], ut[4]


def lag():
    kilder = {x["id"]: x for x in json.loads((DATA / "kilder.json").read_text(encoding="utf8"))["datasett"]}
    serier = json.loads((DATA / "serier.json").read_text(encoding="utf8"))
    vis = json.loads((DATA / "variabler.json").read_text(encoding="utf8"))["variabler"]
    opp = json.loads((DATA / "oppdatert.json").read_text(encoding="utf8"))["tabeller"]
    innh = json.loads((DATA / "innhold.json").read_text(encoding="utf8"))["innhold"]
    ids = [v["id"] for v in vis]
    # lenker som feilet i data/lenkesjekk.json (kjørt med scripts/sjekk_lenker.py) skjules; uten fila vises alle
    sjekk = DATA / "lenkesjekk.json"
    if sjekk.exists():
        res = json.loads(sjekk.read_text(encoding="utf8"))["lenker"]
        skjult = {u for u, r in res.items() if not (isinstance(r["status"], int) and 200 <= r["status"] < 400)}
        for vid in innh:
            innh[vid] = [c for c in innh[vid] if c["url"] not in skjult]
        print(f"lenkesjekk: {len(skjult)} lenker skjult")
    else:
        print("lenkesjekk: data/lenkesjekk.json finnes ikke, alle lenker vises")
    if len(ids) != len(set(ids)):
        feil("dobbel id i variabler.json")
    if set(ids) != set(serier) or set(ids) != set(kilder):
        feil(f"variabler, serier og kilder er ikke de samme: {set(ids) ^ set(serier)} {set(ids) ^ set(kilder)}")
    if set(innh) != set(ids):
        feil(f"innhold.json og variabler.json er ikke de samme: {set(innh) ^ set(ids)}")
    for vid, liste in innh.items():
        urls = [c["url"] for c in liste]
        if len(urls) != len(set(urls)):
            feil(f"{vid}: dobbel lenke i innhold.json")
        for c in liste:
            if not c["url"].startswith("https://www.ssb.no/") or " " in c["url"]:
                feil(f"{vid}: ugyldig lenke {c['url']}")
            if not c.get("tittel") or not c.get("type"):
                feil(f"{vid}: lenke uten tittel eller type")
    ut, nye = [], {}
    for v in vis:
        vid, s = v["id"], serier[v["id"]]
        for r in v["rel"]:
            if r not in ids or r == vid:
                feil(f"{vid}: ugyldig relasjon {r}")
        naa, c1, r1, c5, r5 = regn(vid, s, v["endring"])
        nye[vid] = {"siste": s["periode"][-1], "verdi": naa, "enhet_endring": v["endring"],
                    "c1": c1, "c1_ref": r1, "c5": c5, "c5_ref": r5}
        t = [tid(p) for p in s["periode"]]
        if t != sorted(t):
            feil(f"{vid}: periodene er ikke i rekkefølge")
        gap = [b - a for a, b in zip(t, t[1:])]
        ujevn = max(gap) > 1.25 * min(gap) if gap else False
        siste = s["periode"][-1]
        tabeller = re.findall(r"\d{5}", s["tabell"])
        mangler = [x for x in tabeller if x not in opp]
        if mangler:
            feil(f"{vid}: mangler oppdateringstidspunkt for tabell {mangler}")
        oppdatert = max(opp[x] for x in tabeller)[:10]
        ut.append({
            "id": vid, "emne": v["emne"], "area": v["omraade"], "name": v["navn"], "desc": v["desc"],
            "unit": v["enhet"], "serunit": v.get("serie_enhet", v["enhet"]), "div": v["div"], "dec": v["dec"],
            "val": naa / v["div"], "siste": siste, "sort": slutt(siste), "per": v["per"],
            "c1": c1, "c1ref": r1, "c2": c5, "c2ref": r5, "cu": v["endring"],
            "noter": v["noter"], "rel": v["rel"], "tabell": s["tabell"], "hentet": s["hentet"],
            "utregning": kilder[vid]["utregning"], "frekvens": kilder[vid]["frekvens"],
            "ujevn": ujevn, "oppdatert": oppdatert, "innhold": innh[vid],
            "ser": {"lab": s["periode"], "t": t, "v": [round(x / v["div"], 6) for x in s["verdi"]]},
        })
    return ut, nye


def kontroller(ut, nye):
    por = {x["id"]: x for x in ut}
    # 1. endringene stemmer med data/endringer.json, unntatt de to som er byttet 17.12.2026 og lagt til i denne mappen
    gamle = json.loads((DATA / "endringer.json").read_text(encoding="utf8"))
    for vid, n in nye.items():
        g = gamle.get(vid)
        if g is None:
            feil(f"{vid} mangler i endringer.json (kjør med --skriv-endringer)")
        for k in ("c1", "c5"):
            a, b = n[k], g[k]
            if (a is None) != (b is None) or (a is not None and abs(a - b) > 0.051):
                feil(f"{vid}.{k}: regnet {a}, endringer.json {b}")
        if n["siste"] != g["siste"]:
            feil(f"{vid}: siste periode {n['siste']} mot {g['siste']}")
    # 2. gjenskaper tall fra kildekartet
    s = {k: v for k, v in por.items()}
    def ned(a, b, tekst):
        if abs(a - b) > 1e-6:
            feil(f"{tekst}: {a} mot {b}")
    ned(por["folkemengde"]["val"], 5627400, "folkemengde 2026")
    ned(nye["kpi"]["c1"], 3.3, "KPI tolvmånedersendring november (publisert 3,3)")
    ned(nye["byggekost"]["c1"], 4.5, "byggekostnader siste år (publisert 4,5)")
    ned(nye["oljeinv"]["verdi"], 264659, "olje, sum fire kvartaler")
    ned(por["hoyere"]["ser"]["v"][-1], 46.45, "høyere utdanning 25–66, 2025")
    ned(por["skattetrykk"]["ser"]["v"][-1], 38.8, "skattetrykk 2025")
    ned(por["skattetrykk"]["ser"]["v"][5], 37.5, "skattetrykk 2020")
    ned(nye["nettoinnv"]["c1"], -34.6, "netto innvandring siste år")
    # 3. alle verdier er tall, og ingen serie er tom
    for x in ut:
        if len(x["ser"]["v"]) < 5 or any(v is None for v in x["ser"]["v"]):
            feil(f"{x['id']}: serien har hull")
    # 3b. oppdateringsdatoene er ikke etter hentedatoen
    for x in ut:
        if x["oppdatert"] > "2026-12-17":
            feil(f"{x['id']}: oppdatert {x['oppdatert']} er etter hentedatoen")
    # 4. endringer for prosentpoeng-variabler gir mening: ikke større enn 100
    for x in ut:
        if x["cu"] == "pp" and any(c is not None and abs(c) > 100 for c in (x["c1"], x["c2"])):
            feil(f"{x['id']}: urimelig prosentpoeng")


if __name__ == "__main__":
    ut, nye = lag()
    if "--skriv-endringer" in sys.argv:
        (DATA / "endringer.json").write_text(json.dumps(nye, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
        print("data/endringer.json skrevet fra seriene")
    kontroller(ut, nye)
    UT.parent.mkdir(exist_ok=True)
    UT.write_text(json.dumps({"hentet": "2026-12-17", "variabler": ut}, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"build/data.json: {len(ut)} variabler, {UT.stat().st_size // 1024} kB, alle kontroller gikk opp")
