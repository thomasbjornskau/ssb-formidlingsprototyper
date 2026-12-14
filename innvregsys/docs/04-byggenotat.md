Steg 4 i formidlingsprototype for innvregsys · versjon 0.2 · 14.12.2026 · Status: utkast

# Byggenotat: Innvandrere i utvalgte yrker (innvregsys)

## Hvorfor en forenklet prosess

Thomas ønsket en enkel klikkbar prototype ut fra en håndskisse (14.12.2026). Steg 1–3 er slått sammen til avklaringene under, og det finnes ingen konseptgrafikk. Hvis prototypen skal videre til fag, bør et kort innsiktsnotat skrives først.

## Valg tatt av Thomas

| Dato | Valg |
|---|---|
| 14.12.2026 | Bygg på det statistikkbanken har: 3-siffer, bare innvandrere, 2015–2025, verdensregioner. Spesialuttrekk kan bli versjon 2 |
| 14.12.2026 | «Relativt mange sysselsatte» = minst 5 000 i 2025, samme grense som tabell 09792 |
| 14.12.2026 | Høyre side viser både verdensregion og kjønn |
| 14.12.2026 | Det andre målet står i parentes (andel med antall, og omvendt) |
| 14.12.2026 | Egen 16:9-visning for fullskjerm og presentasjon |
| 14.12.2026 | Antall: den lyse delen går inn under regionsirklene. Andel: stolpen stopper ved 100 prosent før sirklene. Tallet står rett etter den grønne delen |
| 14.12.2026 | Personikon: samme strekperson for alle yrker («user» fra Lucide, variant P2) |
| 14.12.2026 | Alle grafiske elementer i en rad ligger på samme midtlinje, og all tekst under på samme grunnlinje |
| 14.12.2026 | Markørene for tidligere år har nyanse etter alder: 2015 lys, 2020 mørk |

## Valg tatt under byggingen, til vurdering [T]

- Én knapp styrer både utvalget (topp 10) og målet på stolpen.
- I antall-visningen er hele stolpen alle sysselsatte i yrket, og den grønne delen er innvandrere.
- Når tallet etter den grønne delen ville havnet under regionsirklene, legges det i hvit skrift inne i enden av stolpen. Det skjer ikke i dagens utvalg, men regelen ligger der hvis tallene endrer seg.
- Lønn vises på en liggende skala fra 35 000 til 75 000 kr, ikke på en stående som i skissen.
- Andelene er regnet fra antall i 12554, ikke publiserte rater.
- Ikonene for arbeidssted er egne utkast i SSB-ikonstil, ikke fra ikongalleriet og ikke godkjent av profil. Personikonet er «user» fra Lucide (lucide-static 0.468.0, ISC-lisens), valgt blant fire varianter (`grafikk/innvregsys-personvarianter.png`).
- Koblingen mellom yrke og arbeidssted (for eksempel renholdere → kontorbygg) er vår tolkning.
- Regionene er farget etter SSBs todelte landgruppe (rosa: EU/EFTA, Storbritannia, USA, Canada, Australia, New Zealand; lilla: resten av verden). «Nord-Amerika og Oseania» (UD) er lagt i landgruppe 1, selv om gruppen også har små land i Oseania. Alternativene står i `grafikk/innvregsys-fargevarianter-region.png`.
- Fargene for kvinner (`#c78800`) og menn (`#1d9de2`) er de samme som i `lonnyrke`.

## 16:9-visningen

`#skjerm` i adressen, knappen «16:9» eller tastene a og n. Hele flaten tegnes i 1920 × 1080 og skaleres til skjermen, så den ser lik ut på projektor og i skjermbilde. Arbeidssted under yrkesnavnet og to av fotnotene er skjult der. Rad-detaljene åpnes som et lag over raden.

## Kontroller (scripts/lag_data.py)

| Kontroll | Resultat 14.12.2026 |
|---|---|
| K1 verdensregionene summerer til innvandrere i alt | Går opp for alle 17 yrker |
| K2 kvinner + menn = begge kjønn blant innvandrerne | Går opp for alle 17 yrker |
| K3 lønn finnes uten statussymbol | Går opp |
| K4 innvandrere ≤ alle sysselsatte, alle år | Går opp |
| K5 83 kandidatyrker med minst 5 000 sysselsatte | 83 |

## Funn som bør prøves i fagkontrollen [H]

- Alle ti i andelslista har medianlønn under alle yrker. Det gjelder ikke antallslista (ingeniører, sykepleiere).
- Andelen øker i alle 17 yrker som vises, men ikke i alle yrker: hjelpearbeidere i bygg og industri (931) gikk fra 34,4 til 31,6 prosent.
- «Asia» og «Nye EU-land» er brede grupper. Leseren kan tro at de sier mer enn de gjør.

## Merknader fra tabell 12554 [K]

- Alle ett- og totall er endret til 0 eller 3 av personvernhensyn. Det påvirker ikke de valgte yrkene, der K1 og K2 går opp, men små regioner i små yrker kan være avrundet.
- Fra 2015 til mars 2019 var yrkeskode frivillig for frilansere, oppdragstakere og honorarmottakere. Det gir en stor nedgang i uoppgitt yrke fra 2018 til 2019 og kan påvirke endringen fra 2015-markøren [H].

## Åpent

- Variant for land og kjønn (se `grafikk/innvregsys-varianter-land-kjonn.png`).
- Ikonene ferdigstilles med `ssb-ikoner` før de brukes i film.
