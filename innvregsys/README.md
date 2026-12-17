# Innvandrere i utvalgte yrker (`innvregsys`)

> **Prototype.** Laget for å prøve ut formidling av statistikken. Ikke en offisiell SSB-publisering.

**Lenke:** https://thomasbjornskau.github.io/ssb-formidlingsprototyper/innvregsys/
**16:9 for fullskjerm og presentasjon:** https://thomasbjornskau.github.io/ssb-formidlingsprototyper/innvregsys/#skjerm

En enkel prototype som viser hvor viktige innvandrere er blitt for sysselsettingen i enkelte yrker. Den er enklere enn de andre prototypene: én visning med to utvalg, uten konseptgrafikk eller søk.

## Hva den viser

- Topp 10 yrker etter **andel** innvandrere og topp 10 etter **antall**, blant 83 yrker (3-siffer, STYRK-08) med minst 5 000 sysselsatte.
- Per yrke: andel innvandrere i 2025, med markører for 2015 og 2020. Det andre målet står i parentes.
- Medianlønn i yrket mot alle yrker, de tre største verdensregionene, og kjønnsfordelingen blant innvandrerne.
- Ikoner for arbeidssted (egne, i SSB-ikonstil) og person («user» fra [Lucide](https://lucide.dev), ISC-lisens), tenkt gjenbrukt i animasjonsfilm.

## Det statistikkbanken ikke har

- Yrke på 4-siffernivå etter landbakgrunn
- Norskfødte med innvandrerforeldre etter yrke
- Enkeltland per yrke på 3-siffernivå (bare 2-siffer, tabell 12557)
- Tall før 2015 i samme serie

Et spesialuttrekk fra fagseksjonen kan fylle disse hullene i en senere versjon.

## Dokumenter

- `docs/01-innsikt.md`: innsiktsnotat med nøkkelbudskap, misforståelser (H1–H9) og spørsmål til fagkontakten
- `docs/04-byggenotat.md`: valg, kontroller og hva som skal kvalitetssikres
- `docs/grafikk/`: skjermbilder i 16:9 og variantark for land og kjønn

## Kilder og oppdatering

SSB, tabell 12554 (sysselsatte etter yrke og landbakgrunn, statistikken `innvregsys`) og 11418 (yrkesfordelt månedslønn). Rådataene er hentet direkte fra data.ssb.no og ligger uendret i `data/raw/`.

```
python innvregsys/scripts/hent_data.py
python felles/bygg.py innvregsys
python innvregsys/docs/grafikk/lag_varianter.py   # bare ved behov
```
