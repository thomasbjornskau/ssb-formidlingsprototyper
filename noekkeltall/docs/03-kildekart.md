# Kildekart: nøkkeltallstabellen

Dato: 17. desember 2026. Omfang: de 33 variablene som vises for allmennheten. Maskinlesbar versjon: `data/kilder.json`.

## Status

- **33 verifisert:** tabell valgt, spørring testet, tall hentet. Skattetrykk er verifisert som utregning (A1–A4 delt på BNP), ikke som publisert tall.
- **0 uten tabell.** De seks siste ble funnet ved å søke på enkeltord som «dagligrøykere», «varehandelsindeksen» og «god helse».

## Spørsmål til tabell

| Variabel | Tabell | Siste periode | Status | Hentet siste verdi |
|---|---|---|---|---|
| Folkemengde | 05277 | 1.1.2026 | verifisert | 5 627 400 |
| Samlet fruktbarhetstall | 04232 | 2025 | verifisert | 1,48 |
| Innvandrere (andel) | 09817 | 2026 | verifisert | 17,54 % |
| Netto innvandring | 05394 | 2025 | verifisert | 22 324 |
| Fullført videregående | 14871 | 2019–2025 | verifisert | 81,8 % |
| Høyere utdanning | 09599 | 2025 | verifisert | 38,3 % (16 år og over) |
| Sysselsatte | 13760 | 2026M10 | verifisert | 2 913 000 |
| Arbeidsledighet | 13760 | 2026M10 | verifisert | 4,7 % (trend) |
| Månedslønn | 12524 | 2025 | verifisert | 62 070 kr (gjennomsnitt) |
| Selvopplevd god helse | 11190 | 2025 | verifisert | 76 % |
| Daglig røyking | 05307 | 2026 | verifisert | 6 % |
| Median husholdningsinntekt | 14484 | 2024 | verifisert | 485 200 kr |
| Lavinntekt | 06801 | 2024 | verifisert | 12,8 % |
| Investeringer olje og gass | 09602 | 2026K3 | verifisert | 264 659 mill. kr (4 kv.) |
| Kraftproduksjon | 08307 | 2025 | verifisert | 161 793 GWh |
| Industriproduksjon | 07095 | 2026M10 | verifisert | 105,9 |
| Sysselsatte i industri | 09175 | 2026K3 | verifisert | 238,8 tusen |
| Igangsatte boliger | 05808 | 2026M11 | verifisert | 19 566 (jan.–nov.) |
| Byggekostnader | 08651 | 2026M11 | verifisert | 162,1 |
| Eksport av sjømat | 08806 (SITC 03) | 2026M11 | verifisert | 160,4 mrd. kr (jan.–nov.) |
| Gårdsbruk i drift | 12659 | 2025 | verifisert | 36 439 |
| Detaljhandel | 07129 | 2026M10 | verifisert | 95,7 (2021=100) |
| Hotellovernattinger | 14166/14167 | 2026M10 | verifisert | 2 272 048 (okt.) |
| BNP Fastlands-Norge | 09189 | 2025 | verifisert | 4 439 839 mill. kr |
| Husholdningenes konsum | 09189 | 2025 | verifisert | 2 205 808 mill. kr |
| Konsumprisindeks | 14700 | 2026M11 | verifisert | 104,2 |
| Boligpriser | 07221 | 2026K3 | verifisert | 158,3 |
| Skattetrykk | 14668 + 09189 | 2025 | verifisert (utregnet) | 38,8 % (A1–A4 / BNP i alt) |
| Offentlig konsum | 09189 | 2025 | verifisert | 1 250 454 mill. kr |
| Vareeksport | 08792 | 2026M11 | verifisert | 2 031 mrd. kr (jan.–nov.) |
| Handelsbalanse | 08792 | 2026M11 | verifisert | 964 mrd. kr (jan.–nov.) |
| Husholdningsgjeld | 09477 | 2026K3 | verifisert | 204,0 % (gjeldsrate) |
| Boliglånsrente | 10748 | 2026M10 | verifisert | 5,39 % |

## Funn som former tabellen

1. **Ulik ferskhet.** Siste periode varierer fra november 2026 (KPI) til 2024 (inntekt og lavinntekt). Tabellen viser i dag ingen periode per rad. Uten den blir «siste år» tvetydig. Raden trenger en periodeangivelse, for eksempel «nov. 2026» eller «2024».
2. **Ulik frekvens.** Månedlig, kvartalsvis og årlig blandes. Regel for endring: sammenlikn siste observasjon med samme periode ett og fem år tidligere. For boligpris gir det 158,3 mot 153,2 (2025K3) og 136,5 (2021K3), altså +3,3 % og +16,0 %.
3. **Støy i månedstall.** Arbeidsledighet (sesongjustert) er 4,6, 4,1, 4,6, 5,0 og 4,6 de fem siste månedene. Et enkelt månedstall som hovedtall gir et urolig inntrykk. Trend (T) eller treledds glidende gjennomsnitt (3MGG) finnes i samme tabell.
4. **Baseår.** KPI har nå 2025=100 og byggekostnader 2015=100. Indekser i en tabell uten baseår er lite meningsfulle som «tall». Vurder å vise publisert tolvmånedersendring for indekser i stedet for nivå.
5. **Eksempeltallene i skissen avvek.** Fruktbarhet er ikke fallende: 1,48 i 2025 (1,44 i 2024, 1,48 i 2020). Skissen viste fall på 13 %. Alle tall i prototypen må byttes ut.

## Metoder testet

- Hent én statistikkvariabel per spørring, eller bruk csv. Gjennom tilkoblingen mister json-stat2-svar med flere statistikkvariabler rader: KPI ga annenhver måned, kraft ga bare ett år av tre. Tilsvarende fallgruve står i steg 3-skillen.
- Filter med `top(n)` på Tid fungerer. `from(...)` ga tapte rader i flerverdispørringer.
- Variabler som kan elimineres (region, alder, kjønn) gir totalt når de utelates. Variabler som ikke kan elimineres må velges: `Landbakgrunn` (09817) og `ContentsCode` (de fleste).

## Kontroller kjørt

| Kontroll | Resultat |
|---|---|
| Endringer utregnet fra hentede verdier: BNP, konsum, offentlig konsum | +5,1 %, +5,7 %, +4,9 % |
| Fire kvartaler olje og gass summert | 264 659 mill. kr |
| Netto innvandring 2025 mot 2024 | 22 324 mot 34 109, -34,6 % |

Endringer er regnet fra uavrundede verdier i `data/serier.json` og sammenliknet med publiserte tall der tabellen har dem:

| Kontroll | Egen utregning | Publisert |
|---|---|---|
| KPI, tolvmånedersendring november 2026 | 104,2 / 100,9 = 3,3 % | 3,3 % |
| Byggekostnader, tolvmånedersendring november 2026 | 162,1 / 155,1 = 4,5 % | 4,5 % |
| Eksport 2025 i 08792 mot 12024 | 1 778 791 mill. kr | 1 778 791 mill. kr |

De øvrige endringene har ikke noe publisert tall å sammenlikne med.

## Datamengde

33 variabler, hver med omtrent 41 punkter (ti år kvartalsvis, eller færre for årlige). Det gir omkring 1 000 til 1 500 verdier og en JSON-fil på noen titalls kB. API-grensene (800 000 celler per spørring, 30 spørringer per minutt) er ikke en begrensning.

**Valgt 17. desember 2026 (Thomas):** siste 11 punkter per serie, og det kan variere noe fra serie til serie. Praktisk tolket: de 11 siste observasjonene i seriens egen frekvens, pluss samme måned eller kvartal ett til ti år tilbake for månedlige og kvartalsvise serier, slik at sparkline og endring på ett og fem år bygger på de samme punktene. Resultatet ligger i `data/serier.json` (33 serier, én fil, noen titalls kB) og endringene i `data/endringer.json`. Alle 33 ligger nå i serier.

## Hull og hindre

1. Alle 33 har nå en kilde og en serie.
2. **Definisjonsvalg tatt 17. desember 2026** (Thomas ba Claude velge selv): lavinntekt = EU-skala 60 prosent (bekreftet mot metadata, hull 3 er lukket); sysselsatte = AKU, industri = nasjonalregnskapet og merket slik (hull 11); høyere utdanning = 25–66 år, regnet fra antall, 46,45 % i 2025 mot 38,27 % for 16+ (hull 12); fullført videregående = studie- eller yrkeskompetanse (1a + 2a), kullet vises i raden (hull 13); skattetrykk = (A1+A2+A3+A4) / BNP i alt, 38,8 % i 2025 (hull 14); arbeidsledighet = trend (T), 4,7 % i oktober, slik SSBs AKU-artikler melder det (første valg var sesongjustert månedstall, 4,6 %, rettet samme dag fordi det ikke stemte med artikkelen). Valgene kan snus; de ligger i `data/variabler.json` og `data/kilder.json`.
3. Tre filtre er lest fra csv-overskrifter og ikke bekreftet mot metadata: median inntekt (`InntSkattNominellEU`), lavinntekt (`EU2AlleB`, rettet 17.12.2026 fra `EU2Alle`: uten studenthusholdninger gir 11,1 % i 2024, som SSB melder) og investeringer i olje og gass (hva investeringsart elimineres til).
4. Tre tabeller med eliminerte variabler der totalen ikke er sjekket: industriproduksjon (07095), boligpris (07221), boliglånsrente (10748).
5. Dagbok drives av tabellens oppdateringsdato fra søket (hull 23). Oppdateringsdato er ikke det samme som publiseringsdato for statistikken.
6. Femårsverdier er hentet for bare noen få variabler. De fleste mangler.
7. Boliglånsrenten er fra et utvalg banker og kredittforetak, ikke alle lån.

8. Utenrikshandel: eksport og handelsbalanse bruker «hittil i år» fra månedstabellen 08792 (til november 2026), ikke årstabellen 12024 (til 2025). De to stemmer for hele 2025 (eksport 1 778 791 mill. kr). Tallene er ujusterte og blir revidert. Overskuddet og eksportveksten (+23,8 %) drives av olje og gass; raden bør nevne det.
9. Sjømat er SITC 03 (fisk, krepsdyr, bløtdyr), ikke Sjømatrådets definisjon.
10. «Hittil i år» er en tredje periodetype ved siden av siste måned og siste år. Regelen for endring må dekke den.
11. Sysselsatte finnes i to definisjoner: AKU (13760, 2 913 tusen i 2026M10, og 11154) og nasjonalregnskapet (09175, 3 068,9 tusen i 2026K3). Industri hentes fra nasjonalregnskapet fordi AKU-tabellen undertrykker små næringsgrupper (`..`) og summen av industrigruppene da ikke går å regne ut. Raden «Sysselsatte» og raden «Sysselsatte i industri» viser dermed ulike kilder; velg én eller forklar forskjellen.
12. Høyere utdanning: andelen må regnes ut fra antall. Publisert prosent er avrundet til hele tall og kan ikke brukes til endring. Avgjør om nevneren skal være 16 år og over (38,3 %) eller 25–66 år.
13. Fullført videregående: tidsvariabelen er en kohort (2019–2025), så «siste år» betyr forrige kohort og «siste 5 år» betyr kohorten fem trinn tilbake (2014–2020). Raden må vise kohorten, ikke et årstall. Fullført regnes som studie- eller yrkeskompetanse (1a + 2a). Kohorttolkningen er ikke bekreftet mot Om statistikken.
14. Skattetrykk: skatter og avgifter delt på BNP. A4 (trygde- og pensjonspremier, 512,9 mrd. kr) inneholder mer enn trygde- og arbeidsgiveravgift. BNP i alt (5 585 mrd.) eller Fastlands-Norge (4 440 mrd.) gir 38,8 % eller 48,8 % med A4, fordi petroleumsskatter ligger i telleren. Ikke kontrollert mot SSBs egen definisjon av skattetrykk.
15. God helse: tabell 11190 har bare åtte målinger (1998–2025, siste foregående 2019). «Siste år» og «siste 5 år» passer ikke; raden må vise forrige måling og årstallet.
16. Røyking publiseres som hele prosent fra et utvalg på 4 660 respondenter. Endringen på 1 prosentpoeng er innenfor usikkerheten; raden bør ikke farges som endring uten forbehold.
17. Husholdningsgjeld: gjeldsraten er 204,0, men hva den måles mot (trolig disponibel inntekt) står ikke i tabelltittelen. Bekreft før beskrivelsen skrives.
18. Igangsatte boliger er ujusterte månedstall (sesongsvingende, 1 164 til 2 421 i 2026); hittil i år er derfor brukt. Tallene revideres.
19. Detaljhandel er en volumindeks med 2021 som baseår. Vis endring (−0,3 %, −4,2 %), ikke nivå.
20. Investeringer i olje og gass: bare 14 kvartaler er hentet (2023K2–2026K3). Fire kvartaler til 2026K3 mot de fire foregående gir −2,0 %. Endring på fem år kan ikke regnes uten kvartalene fra 2021K4 til 2022K3; hent dem hvis raden skal ha langsiktig endring.
21. Rettelser 17.12.: byggekostnadene var først oppgitt som 160,3 (2026M09) med tolvmånedersendring 4,5. Riktig er 162,1 i november med 4,5; i september var endringen 4,1. KPI-endringen 3,3 gjelder november, ikke oktober (3,6).
22. Serier med uregelmessige eller korte tidspunkter: god helse (åtte målinger), videregående (seks kohorter) og oljeinvesteringer (14 kvartaler) har færre enn 11 punkter, og sparkline blir kortere.

23. Dagbok bruker tabellens oppdateringstidspunkt (`updated` i ssb_search, lagret i `data/oppdatert.json`, hentet 17.12.2026), ikke publiseringsdato for statistikken. En revisjon gir også ny dato, og tabeller med to kilder (skattetrykk) bruker den nyeste. Eksempel: tabell 05277 (folkemengde 1.1.2026) står med 31.08.2026, selv om tallet kom tidligere. Siste 14 dager gir 10 av 33 variabler, siste 30 dager 19. Dagbok er et øyeblikksbilde fra hentedatoen og blir ikke oppdatert av seg selv; ekte Dagbok krever at siden henter `updated` på nytt, eller at et skript kjøres ved hver publisering.
24. Gjeldsraten er ikke bekreftet mot tabellens beskrivelse (hull 17 gjelder fortsatt). Tabell 09477 oppgir bare «gjelds- og fordringsrater (prosent)».
25. Skattetrykk: toppen i 2022 (42,1 %) skyldes petroleumsskatter i telleren. Det er et argument for å vise også Fastlands-variant, men den gir 48,8 % og er ikke SSBs mål.
26. Fargen rød betyr tidligere bare negativ endring, så fallende ledighet og røyking ble rødt. Løst 17.12.2026 ved å ta bort fargen fra endringstall: fortegnet (−) bærer retningen, og SSB vurderer ikke om en endring er god eller dårlig. Skal god/dårlig-farge tilbake, trenger hver variabel en redaksjonelt begrunnet retning (fallende fruktbarhet, stigende boligpriser og fallende ledighet er ikke i samme kategori).
27. Innholdslenkene (↑) er samlet for hånd 17.12.2026 fra søk på ssb.no, i `data/innhold.json`. Bare adresser som kom opp i søkeresultatene er tatt med, og ingen er åpnet og kontrollert i nettleser. Seks variabler mangler en egen statistikkside i lenkene (innvandrere, sysselsatte, ledighet, industriproduksjon, overnatting, gjeld), fordi adressen ikke kom opp. To lenker bruker eldre adresseform (røyk, igangsatte boliger) og kan omdirigeres. Artiklene blir eldre med tiden: de må enten kobles til SSBs publiseringskalender eller hentes ved bygging.
28. Innholdet er fortsatt bare artikler og statistikksider. Publikasjoner, analyser og metodenotater, som skisseplanen nevner, er ikke kartlagt.
29. Rettelser 17.12.2026 etter kontroll mot SSBs egne artikler: arbeidsledighet (trend, ikke sesongjustert) og lavinntekt (uten studenthusholdninger). Det viser at filtervalg i tabeller bør sammenlignes med det SSB selv melder, ikke bare med metadata.
30. Lenkene i innhold.json kan nå sjekkes med `scripts/sjekk_lenker.py`, men skriptet er ikke kjørt: sandkassen når ikke ssb.no. Å koble artiklene til publiseringskalenderen er ikke gjort, fordi SSB ikke har et åpent endepunkt jeg har kunnet bekrefte.
