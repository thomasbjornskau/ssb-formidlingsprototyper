# Nøkkeltallstabell (noekkeltall)

> **Prototype, ikke en offisiell SSB-publisering.** Tallene er fra statistikkbanken, hentet 17. desember 2026. Tolkninger, definisjonsvalg og tekster er ikke kvalitetssikret.

**Se prototypen:** [https://thomasbjornskau.github.io/ssb-formidlingsprototyper/noekkeltall/index.html](https://thomasbjornskau.github.io/ssb-formidlingsprototyper/noekkeltall/index.html)

Spørsmålet: kan et helt statistikknettsted som ssb.no åpne med en nøkkeltallstabell? Prototypen er en pen tabell i Tufte-stil med 33 variabler for allmennheten, fordelt på tre emner (Person, Næringer, Økonomi) og 16 statistikkområder. Hver rad har begrep og beskrivelse, siste tall med benevning og periode, endring siste år og siste fem år, og en sparkline.

Tre faner: **Årbok** (alle variabler), **Dagbok** (variabler med nylig oppdaterte tabeller, siste 14 dager, 30 dager eller alle) og **Min bok** (variabler du har satt stjerne på, lagres i nettleseren). Hver rad åpner en visning med fire retninger: ← nettverk av relaterte variabler, → dashbord med tidsserien, ↓ metadata, ↑ innhold (lenker til SSBs egne sider, samlet for hånd).

## Hva er ekte og hva er ikke

| | Status |
|---|---|
| Tall, serier og endringer | Ekte, fra Statistikkbanken. Endringene regnes fra seriene i `scripts/lag_data.py` og kontrolleres mot kildekartet |
| Beskrivelser og «Gode å vite» | Skrevet av Claude fra tabellene og kildekartet, ikke kvalitetssikret |
| Nettverket | Håndplukkede relasjoner, ikke målte sammenhenger |
| Dagbok | Tabellenes oppdateringsdato fra Statistikkbanken (`data/oppdatert.json`), øyeblikksbilde fra 17.12.2026. Ikke nødvendigvis første publisering av tallet |
| Innhold (↑) | Ekte lenker til SSB.no, samlet for hånd 17.12.2026 (`data/innhold.json`). Ikke åpnet i nettleser, ikke koblet til publiseringskalenderen |
| Viderekomne og eksperter | Ikke laget |

## Bygg og data

- `data/kilder.json`, `data/serier.json`, `data/endringer.json`: kildekart, rådata i serier og endringer. `data/variabler.json`: visning og tekster per variabel. `data/oppdatert.json`: oppdateringstidspunkt per tabell, til Dagbok.
- `scripts/lag_data.py`: regner endringene på nytt fra seriene, stopper med feil hvis de ikke stemmer med `endringer.json` eller med tall som er telt for hånd (KPI 3,3 %, byggekostnader 4,5 %, folkemengde, olje, skattetrykk). Kjør `python scripts/lag_data.py --skriv-endringer` etter å ha endret seriene.
- Bygg fra roten av repoet: `python felles/bygg.py noekkeltall`.
- Skriften er Gill Sans der den finnes (Apple), ellers Calibri eller Trebuchet. Siden har ingen eksterne kall.
- Dataene hentes ikke automatisk. Oppdatering betyr ny henting gjennom SSB-tilkoblingen etter reglene i `docs/03-kildekart.md`.

## Dokumenter

- [docs/03-kildekart.md](docs/03-kildekart.md): tabeller, definisjonsvalg, kontroller og 26 hull og hindre

## Lenkesjekk
`python3 -I scripts/sjekk_lenker.py` på en maskin med nettilgang sjekker alle lenkene i `data/innhold.json` og skriver `data/lenkesjekk.json`. Den er ikke kjørt ennå, fordi byggesandkassen ikke når ssb.no.
Bygget leser `data/lenkesjekk.json` hvis den finnes og skjuler lenker som ikke svarer med 200–399. Uten fila vises alle. Tabelllenkene til Statistikkbanken vises alltid.
