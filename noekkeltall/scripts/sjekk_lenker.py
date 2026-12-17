"""Sjekker at lenkene i data/innhold.json svarer (HTTP 200 etter omdirigering).

Kjøres på en maskin med nettilgang, ikke i byggesandkassen:
    python3 -I scripts/sjekk_lenker.py
Skriver data/lenkesjekk.json med dato og status per lenke. Bygget leser den ikke ennå.
Avslutter med kode 1 hvis noen lenke feiler, og med kode 2 (uten å skrive fila) hvis mer enn halvparten feiler.
"""
import json, sys, time, urllib.request, urllib.error
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
innhold = json.loads((DATA / "innhold.json").read_text(encoding="utf8"))["innhold"]
urls = sorted({c["url"] for liste in innhold.values() for c in liste})
res, feil = {}, 0
for u in urls:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "nokkeltall-lenkesjekk"}), timeout=20)
        res[u] = {"status": r.status, "endelig": r.geturl()}
    except urllib.error.HTTPError as e:
        res[u] = {"status": e.code}; feil += 1
    except Exception as e:
        res[u] = {"status": str(e)[:80]}; feil += 1
    time.sleep(0.5)
if feil > len(urls) / 2:  # nesten alt feiler: sannsynligvis blokkert eller uten nett, ikke døde lenker. Ikke skjul alt.
    print(f"{feil} av {len(urls)} feilet: ser ut som blokkering eller nettfeil, skriver ikke lenkesjekk.json")
    sys.exit(2)
(DATA / "lenkesjekk.json").write_text(json.dumps({"dato": date.today().isoformat(), "lenker": res}, ensure_ascii=False, indent=1), encoding="utf8")
print(f"{len(urls)} lenker, {feil} feil")
sys.exit(1 if feil else 0)
