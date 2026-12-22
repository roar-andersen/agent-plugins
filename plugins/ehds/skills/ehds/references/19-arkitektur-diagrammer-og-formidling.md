# Arkitektur, diagrammer og formidling

Fila beskriver arkitekturmodellen, diagramsettet og hvordan EHDS formidles til folk uten bakgrunn. Modellen er en tegning av påstandene i `lookup/paastander.json`. Den har ingen opplysninger som ikke står der. Statusmerkingen er forklart i `00-kilder-merking-og-deling.md`.

Søkeord: diagram, arkitektur, C4, LikeC4, Mermaid, PlantUML, C4-PlantUML, visning, målbilde, løsningskart, kontekstdiagram, dataflyt, presentasjon, lysbilder, dreiebok, kjernefortelling, formidling, ledergruppe, klarspråk, statusfarge, stiplet, kanal og spor

## Innhold

- Modellen
- Diagramsettet
- Regler for alle diagrammer
- Slik tegner du
- Mermaid i praksis
- Endre modellen
- Formidling og presentasjoner
- Delingskontroll før levering

## Modellen

Modellen ligger i `modell/` i pluginen og er skrevet i LikeC4. `scripts/diagram.py eksporter` validerer den og skriver `lookup/modell.json`, som tegneskriptet leser. JSON-fila er generert og skal ikke redigeres for hånd. `valider.py` kontrollerer at den er i takt med `.c4`-filene.

| Fil | Innhold |
|---|---|
| `spesifikasjon.c4` | Elementtyper, statustagger og relasjonstyper |
| `eu.c4` | HealthData@EU, andre land, personer |
| `norge.c4` | Dagens ordning og planlagte løsninger, med to statusakser per element |
| `relasjoner.c4` | Flytene, med påstands-ID per relasjon |
| `views.c4` | Visningene i diagramsettet |

Hvert norsk element har nøyaktig én beslutningsstatus og én implementasjonsstatus. Dagens ordning (`fhiIdag` med helsedata.no, Helsedataservice og Munin) har statusen den har nå. {NO-DAG-007} For resten gjelder beslutningsstatus elementets rolle i målbildet for EHDS. helsedata.no står derfor to ganger: som dagens portal (Gjeldende) og som utvidet portal for EHDS (Forslag). {NO-LOS-001} Hvert element og hver relasjon har `metadata { paastander '…' }` som viser til påstandene. Påstandene har kildene.

## Diagramsettet

Ett diagram svarer på ett spørsmål.

| Visning | Spørsmål | Bygger på |
|---|---|---|
| `idag` | Hvordan søker man om helsedata i Norge nå? | 14 |
| `kontekst` | Hvem og hva inngår i målbildet? | 13, 16 |
| `losninger` | Hva finnes, hva er besluttet, og hva vurderes? | 16 |
| `soknad` | Hvordan kommer en søknad fra et annet land til Norge? | 06, 07, 16 |
| `statistikk` | Hva får man svar på med en forespørsel om statistikk? | 05 |
| `dataflyt` | Hvordan når dataene forskeren? | 09, 16 |
| `innbyggertjenester` | Hvordan reserverer innbyggeren seg? | 17 |
| `funn` | Hvem varsler hvem om vesentlige funn? | 17 |
| `tilkobling` | Hvordan skal Norge kobles til HealthData@EU? | 07, 10 |

Diagrammer som ikke passer i modellen, finnes som ferdige Mermaid-maler i `assets/mermaid-maler.md`. Statusreglene under gjelder også for dem.

| Mal | Spørsmål | Bygger på |
|---|---|---|
| `tidslinje` | Når gjelder reglene? | 01 |
| `saksgang` | Hvordan behandles en søknad om datatillatelse? | 05 |
| `veivalg` | Tillatelse eller statistikk? | 05 |
| `tilstander` | Hvilke tilstander kan søknaden og tillatelsen ha? | 05 |
| `spor` | Hva er avklart om kanal og spor i Norge? | 15 |

## Regler for alle diagrammer

1. **Farge viser beslutningsstatus.** Grønt for Gjeldende og Besluttet, oransje og brunt for Forslag og Plan, rødt for Åpent, grått for eksterne systemer. Begge statusene står også som tekst i boksen.
2. **Stiplet strek viser en uavklart flyt.** Det gjelder et åpent valg eller en flyt uten belegg i offentlige kilder. Eksempler er leveransen til SPE {NO-LOS-007} og kanalen for vesentlige funn {NO-INNB-004}.
3. **Forslag tegnes aldri som besluttet.** Statusløft krever beslutningsdokument (se 00). Det nasjonale kontaktpunktet er for eksempel et forslag {NO-LOS-004}, og antallet tilgangsorganer er åpent {NO-ORG-005}.
4. **Hvert målbildediagram har to opplysninger.** Det ene er kunnskapsdatoen. Det andre er at forordningen ikke gjelder i Norge før EØS-innlemmelse og lov. `diagram.py` legger merknaden på automatisk. Behold den, og skriv den selv i diagrammer du lager for hånd. {NO-LOV-001}
5. **Kanal og spor vises hver for seg** så lenge spørsmålet er åpent. «Via helsedata.no» er ikke det samme som «nasjonalt spor». {NO-SPOR-002}
6. **Helsedata går ikke gjennom HealthData@EU i Release 9.** Tegn ikke helsedataflyt gjennom sentralplattformen. {EU-INFRA-205}
7. **Høyst sju til ni bokser.** Flere bokser betyr at diagrammet svarer på to spørsmål.
8. **Ingen teknologinavn i oversiktsdiagrammer.** AS4, eDelivery og dispatcher hører hjemme i `tilkobling`. `soknad` viser bare hvem som sender og svarer.
9. **Bruk de norske begrepene** fra `02-begreper-og-roller.md`, med engelsk i parentes der leseren trenger det.

## Slik tegner du

Kjør fra skillmappen (`skills/ehds` i pluginen). Skriptet bruker bare Pythons standardbibliotek og leser `lookup/modell.json`.

| Kommando | Gir |
|---|---|
| `python scripts/diagram.py liste` | Visningene med tittel |
| `python scripts/diagram.py mermaid soknad` | Mermaid-flytskjema med statusfarger, standard |
| `python scripts/diagram.py mermaid soknad --retning LR` | Liggende diagram, passer på lysbilder |
| `python scripts/diagram.py mermaid soknad --markdown` | Kodeblokk med merknad og tegnforklaring, klar til å lime inn |
| `python scripts/diagram.py mal` | Malene med spørsmål. `mal tidslinje` gir koden |
| `python scripts/diagram.py stil` | Statusfargene som `classDef`-linjer, til egne flytskjemaer |
| `python scripts/diagram.py plantuml soknad` | C4-PlantUML, valgfritt |
| `python scripts/diagram.py forklaring soknad` | Tabell over elementer og relasjoner med status, påstander og kildemerker |
| `python scripts/diagram.py sjekk` | Om `modell.json` er i takt med `.c4`-filene |
| `python scripts/diagram.py eksporter` | Validerer modellen og skriver `modell.json`. Krever Node.js |

`mermaid`, `mal`, `plantuml` og `forklaring` tar `--ut FIL`. Lever gjerne Mermaid-koden og forklaringstabellen sammen, så leseren ser hvilke kilder som ligger bak hver boks.

PlantUML trenger en lokal PlantUML-installasjon for å bli et bilde.

## Mermaid i praksis

Velg i denne rekkefølgen: en visning fra modellen, en mal, og først deretter et diagram skrevet for hånd. De to første er kontrollert mot påstandene.

| Leseren spør | Diagramtype | Start med |
|---|---|---|
| Hvem og hva henger sammen? | `flowchart` | Visning fra modellen |
| Når skjer det? | `timeline` | Malen `tidslinje` |
| Hvem gjør hva, i hvilken rekkefølge? | `sequenceDiagram` | Malen `saksgang` |
| Hva skal jeg velge? | `flowchart` med `{"spørsmål"}` | Malen `veivalg` |
| Hvilken status kan saken ha? | `stateDiagram-v2` | Malen `tilstander` |

**Unngå** `gantt` for frister som løper fra en hendelse («tre måneder fra komplett søknad»). Typen krever kalenderdatoer, og da ser eksempeldatoer ut som fakta. `C4Context` i Mermaid er merket som eksperimentell og har ikke statusfargene. Bruk flytskjemaene fra modellen.

**Skriver du et diagram for hånd:**

1. Finn påstanden for hver boks og pil. Mangler den, er boksen ikke dekket av grunnlaget. Ta den ut, eller merk den som brukerens egen opplysning.
2. Bruk `classDef`-linjene fra `diagram.py stil`, og skriv statusen som tekst i boksen. Andre diagramtyper enn flytskjema har ikke statusfargene. Skriv statusen i tittel, notat eller hendelse.
3. Legg inn merknaden med kunnskapsdato og EØS-forbehold (regel 4), og list påstandene under diagrammet.

**Feller i syntaksen:**

| Problem | Løsning |
|---|---|
| Kolon i `title:` i hodet stopper hele diagrammet | Sett tittelen i anførselstegn: `title: "EHDS: tidslinje"` |
| Parenteser og andre tegn i en boks uten anførselstegn stopper diagrammet | Skriv alltid `id["Tekst (art. 67)"]` og `-->|"tekst"|` |
| `end` med små bokstaver som ID stopper flytskjemaet | Bruk en annen ID |
| `title:` i hodet vises ikke i `timeline` | Skriv `title …` som første linje under `timeline` |
| En rad uten dato i `timeline` ser ut som et senere tidspunkt | Legg forbehold om Norge i tittelen eller i teksten under |
| Gruppetittel på to linjer havner bak boksene i `subgraph` | Kort tittel, eller `subGraphTitleMargin` i hodet som i malen `spor` |
| Kolon i en hendelse i `timeline` deler den i to | Skriv om uten kolon |
| Semikolon i en melding i `sequenceDiagram` stopper diagrammet | Bruk punktum eller komma |
| `1. ` først i en boks tolkes som liste | Skriv `1) ` eller ta bort tallet |
| Anførselstegn inne i en tekst | Bruk «» eller `#quot;` |

**Visning og bilder.** GitHub og GitLab tegner Mermaid-blokker direkte i Markdown. Andre verktøy kan trenge en utvidelse og kan ha en eldre versjon som mangler nyere diagramtyper. Til Word og PowerPoint trengs et bilde, helst SVG. Det kan lages lokalt med Mermaid CLI, som laster ned en nettleser første gang:

```bash
npx --yes @mermaid-js/mermaid-cli -i diagram.mmd -o diagram.svg
```

At koden kan leses av Mermaid, betyr ikke at bildet er bra. Se etter tekst som er skjult eller overlapper, særlig med `--retning LR`. Får du ikke tegnet diagrammet, si fra om at det ikke er sett som bilde. Ikke bruk en nettjeneste i stedet (se delingskontrollen nederst).

## Endre modellen

1. Endre eller legg til påstanden i `lookup/paastander.json` først, med kilde.
2. Endre `.c4`-filene. Bruk statustaggene fra `spesifikasjon.c4` og legg påstands-ID-ene i `metadata`.
3. Kjør `python scripts/diagram.py eksporter`. Den kjører `npx --yes likec4@<versjon> validate` og `export json`. LikeC4 lastes ned til npm-hurtigbufferen, ikke til repoet, og ingen `node_modules` legges i pluginen.
4. Kjør `python scripts/valider.py`. Den kontrollerer at hvert norsk element har gyldige verdier på begge statusaksene, at de stemmer med taggene, og at alle påstands-ID-ene finnes. CI eksporterer modellen på nytt og sammenligner.
5. Tegn de berørte visningene og se på dem før de brukes.

Uten Node.js kan modellen ikke eksporteres. Da kan diagrammene fortsatt tegnes fra den sist eksporterte `modell.json`.

## Formidling og presentasjoner

Bygg på kjernefortellingen i `assets/kjernefortelling.md`. Dreieboken i `assets/presentasjonsdreiebok.md` har et forslag til lysbilder med en gjennomgående sak: en forsker trenger data fra Norge og et annet europeisk land.

Grep som virker:

- **Én påstand per lysbilde.** Overskriften er selve påstanden som hel setning. Tekst som ikke støtter overskriften, flyttes til notatfeltet.
- **I dag først.** Tilhørerne forstår det nye lettere når de har sett dagens ordning.
- **Hverdagsord.** Si «tilgangsorgan» og forklar det første gang. Si «sikkert analyserom» og forklar SPE i notatfeltet.
- **Vis status på lysbildet.** Skriv «foreslått», «ikke besluttet» eller «åpent» der det gjelder. Avslutt med et lysbilde som skiller bestemt, foreslått og åpent.
- **Bilder framfor C4.** Bruk visningene med få bokser. De detaljerte bildene og forklaringstabellene passer i vedlegg.
- **Kilder i notatfeltet.** Legg kildemerkene fra referansene i notatfeltet, ikke på lysbildet.
- **Tilpass målgruppen.** En ledergruppe trenger beslutninger, frister og risiko (13, 16, 18). Forskere trenger søknad, frister og sikre miljøer (05, 09, 14, 15). Innbyggere trenger rettighetene (17). Arkitekter trenger infrastruktur og metadata (07, 10, 16).

Lysbilder lages med det verktøyet brukeren har, for eksempel en skill for PowerPoint. Spør etter malen hvis virksomhetens mal skal brukes.

## Delingskontroll før levering

Grunnlaget i denne pluginen er offentlig. Det er likevel brukerens materiale som leveres, og det kan inneholde mer.

- Bruk aldri eksterne tegnetjenester (for eksempel nettjenester som gjør Mermaid- eller PlantUML-kode om til bilde via URL) for diagrammer som kan inneholde interne opplysninger. Koden sendes da til tredjepart. Tegn lokalt.
- Opplysninger fra et privat tillegg brukes bare i modus Intern eller i Ekstern med særskilt godkjenning (se 00). De legges aldri inn i `modell/` i dette repoet.
- Kontroller foredragsnotater, diagramkilder, kommentarer, skjulte lysbilder og filmetadata før ekstern levering.
- Merking som «foreløpig» gjør ikke internt materiale delbart.
