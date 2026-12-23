---
name: ehds
description: Source-based knowledge about the European Health Data Space (EHDS, helsedataforordningen, Regulation (EU) 2025/327), mainly secondary use of health data (sekundærbruk av helsedata) and implementation in Norway. Covers health data access bodies (HDAB, helsedatatilgangsorgan), data permits and requests, multi-country applications via HealthData@EU, secure processing environments, HealthDCAT-AP metadata, fees, implementing acts, the Norwegian bill, FHI's role, the two proposed legal tracks, national solutions, opt-out (reservasjon) and significant findings. Claims carry source and decision status, and implementation status where relevant. Includes an architecture model with diagram scripts, presentation material and a source watch (status, sjekk, oppdater). Use when the user asks about EHDS, det europeiske helsedataområdet, secondary use of health data in the EU or Norway, or wants EHDS diagrams (Mermaid), presentations or a freshness check.
---

# EHDS: sekundærbruk av helsedata i EU og Norge

Skillen gir kildebasert kunnskap om forordning (EU) 2025/327 om det europeiske helsedataområdet (EHDS). Hovedvekten ligger på sekundærbruk av helsedata på tvers av landegrenser og på den norske gjennomføringen. Primærbruk (pasientjournaler, MyHealth@EU, EHR-systemer) dekkes bare der den grenser mot sekundærbruk.

Svar på norsk bokmål med mindre brukeren ber om noe annet.

## Først: kunnskapsdatoen

Les `knowledgeDate` og `staleAfterDays` i `lookup/knowledge-basis.json`. Kunnskapsdatoen er datoen da grunnlaget sist ble kontrollert mot kildene.

- Er det gått mer enn `staleAfterDays` dager siden kunnskapsdatoen, si det i svaret. Tilby da `status` eller `sjekk` (se under).
- Spørsmål om hva som er besluttet, vedtatt eller på høring, besvares «per <kunnskapsdato>». Når en påstand har nyere statusdato (`asOf`), bruk den datoen for akkurat den påstanden. Kjør `kildevakt.py status` når svaret avhenger av en frist, og si fra om en frist er nær eller en nøkkelkilde står for tur. Nye rettsakter, norske beslutninger og frister endrer seg raskt.

## Slik svarer du

1. Finn riktig referanse i kartet under. Les bare de referansene spørsmålet trenger. Bruk `lookup/knowledge-index.json` (søkeord, artikler, kilder og påstander per fil) når du er usikker.
2. Hold deg til det referansene sier. Oppgi kildemerket, for eksempel `[EHDS art. 67 nr. 3]` eller `[HN pkt. 7.1.3.3, s. 98]`. Kildene er forklart i `lookup/knowledge-basis.json`.
3. Vis status når svaret gjelder noe som ikke er gjeldende rett eller i bruk. Skriv for eksempel «foreslått, ikke besluttet» eller «åpent».
4. Skill mellom hva forordningen krever i EU og hva som gjelder i Norge. Forordningen gjelder ikke i Norge før den er innlemmet i EØS-avtalen og gjennomført i norsk lov.
5. Merk egne vurderinger som tolkning. Finn aldri på artikkelnumre, datoer eller beslutninger. Mangler grunnlaget svar, si det og pek på `references/18-apne-sporsmal-og-beslutninger.md` eller på søk i kildene.

## Kart over referansene

| Spørsmål om | Referanse |
|---|---|
| Kildemerker, statusfelter, påstands-ID, deling og privat tillegg | `references/00-kilder-merking-og-deling.md` |
| Rettsakten, ikrafttredelse, anvendelsesdatoer, forholdet til GDPR og annet regelverk | `references/01-ehds-oversikt-og-tidslinje.md` |
| Definisjoner og roller, norsk og engelsk | `references/02-begreper-og-roller.md` |
| Hvem som må dele, datakategorier, tillatte formål og forbudt bruk | `references/03-virkeomrade-data-formal-og-forbud.md` |
| Tilgangsorganer (HDAB), helsedatainnehavere og helsedatabrukere | `references/04-hdab-dataholdere-og-databrukere.md` |
| Søknad, datatillatelse, statistikkforespørsel, frister | `references/05-soknad-tillatelse-og-foresporsel.md` |
| Flerlandssøknad og grenseoverskridende tilgang | `references/06-grenseoverskridende-tilgang.md` |
| HealthData@EU, kontaktpunkter, Release 9, eDelivery | `references/07-healthdata-eu-infrastruktur.md` |
| EHDS-styret, gjennomføringsrettsakter, delegerte rettsakter, komitéuttalelser, høringer, EU4Health-utlysninger | `references/08-eu-styring-og-rettsakter.md` |
| Personvern, behandlingsansvar, pseudonymisering, sikre behandlingsmiljøer (SPE) | `references/09-personvern-ansvar-og-sikre-miljoer.md` |
| Datasettbeskrivelser, HealthDCAT-AP, kataloger, kvalitets- og nyttemerke | `references/10-metadata-kataloger-og-kvalitet.md` |
| Gebyrer, tilbakekall, overtredelsesgebyr, klage, sanksjoner | `references/11-gebyrer-klage-og-handheving.md` |
| Tredjeland, internasjonale organisasjoner, lagring i EU og fjerntilgang | `references/12-internasjonal-tilgang-og-tredjeland.md` |
| Norge: EØS-prosessen, lovforslaget, organisering av tilgangsorganene, budsjett | `references/13-norge-rettslig-status-og-lovarbeid.md` |
| Norge: dagens ordning (helsedata.no, Helsedataservice, frister, priser) | `references/14-norge-dagens-ordning.md` |
| Norge: to spor, kanal og spor, likebehandling og betaling | `references/15-norge-spor-kanaler-og-likebehandling.md` |
| Norge: planlagte løsninger, ansvar, veikart, kostnader | `references/16-norge-malbilde-losninger-og-ansvar.md` |
| Reservasjon, vesentlige funn, innsyn, grensen mot primærbruk | `references/17-innbyggerrettigheter-og-tjenester.md` |
| Beslutninger, åpne spørsmål og motstrid, i Norge og EU | `references/18-apne-sporsmal-og-beslutninger.md` |
| Modellen, diagrammer, presentasjoner og delingskontroll | `references/19-arkitektur-diagrammer-og-formidling.md` |
| Kildevakt og oppdatering av grunnlaget | `references/20-oppdatering-av-kunnskapsgrunnlaget.md` |

## Status

Påstandene i `lookup/paastander.json` har stabile ID-er som `{NO-ORG-001}` og flere statusfelter:

- **Beslutningsstatus:** Gjeldende, Besluttet, Forslag, Plan, Åpent
- **Implementasjonsstatus:** I bruk, Delvis innført, Under utvikling, Må etableres, Uavklart
- **Rettsaktstatus:** Utkast, På høring, Vedtatt, I kraft, Anvendelig
- **Belegg:** Kilde eller Tolkning

Regler:

- Forslag, anbefalinger og planer framstilles aldri som besluttet. Statusløft krever beslutningsdokument.
- En positiv uttalelse fra EHDS-komiteen er et steg før Kommisjonens vedtak. Skill mellom høringsutkastet, teksten komiteen stemte over og en vedtatt rettsakt.
- Et råd som «tar til orientering» eller «slutter seg til retningen», har ikke besluttet. Det samme gjelder en virksomhet som «anbefaler».
- Når kilder spriker, vis begge og pek på motstridstabellene i 18.

Typiske feller:

- Forordningen trådte i kraft 25.3.2025. Sekundærbruk, også reservasjonsretten og tilgangsorganenes plikter, anvendes i EU først fra 26.3.2029, med unntak. Oppgi datoen for den konkrete regelen.
- FHI er utpekt som koordinerende tilgangsorgan. FHI er bare foreslått som nasjonalt kontaktpunkt, og antallet tilgangsorganer er åpent.
- Kanal og spor er ulike ting. Kanalen er stedet søknaden sendes inn, sporet er regelverket den behandles etter. Om kanalen avgjør sporet, er åpent (se 15).
- Release 9 av HealthData@EU sender metadata og saksopplysninger, ikke helsedata. Det beskriver utgivelsen og er ikke en regel.
- helsedata.no er portalen i dagens ordning. At den også skal brukes for EHDS, er et forslag.

## Diagrammer og presentasjoner

Arkitekturmodellen er skrevet i LikeC4 i `modell/` i pluginens rot. Den er eksportert til `lookup/modell.json`. Tegn fra skillmappen:

```bash
python scripts/diagram.py liste
python scripts/diagram.py mermaid soknad        # standard. --retning LR for lysbilder, --markdown med tegnforklaring
python scripts/diagram.py mal                   # maler: tidslinje, saksgang, veivalg, tilstander, spor
python scripts/diagram.py stil                  # statusfarger til egne Mermaid-diagrammer
python scripts/diagram.py plantuml soknad       # C4-PlantUML, valgfritt
python scripts/diagram.py forklaring soknad     # status, påstander og kilder per boks
```

Bruk `python3` der `python` ikke finnes. Bruk en visning eller en mal fra `assets/mermaid-maler.md` før du skriver Mermaid for hånd. Valg av diagramtype og feller i syntaksen står i avsnittet «Mermaid i praksis» i referanse 19. Lever Mermaid-koden sammen med forklaringstabellen. Følg diagramreglene i `references/19-arkitektur-diagrammer-og-formidling.md`. Tegn aldri via eksterne nettjenester som gjør diagramkode om til bilde.

Til presentasjoner: `assets/kjernefortelling.md` er fortellingen i klarspråk med status per punkt. `assets/presentasjonsdreiebok.md` har lysbilder med en gjennomgående sak.

## Deling

- Grunnlaget i skillen er offentlig og bygger bare på offentlige kilder.
- Interne opplysninger brukes bare når brukeren selv peker på et privat tillegg i økten (se `references/00-kilder-merking-og-deling.md`). De legges aldri inn i pluginen.
- Interne navn og opplysninger sendes aldri til nettsøk, eksterne diagramtjenester eller offentlige CI-jobber.
- Ber brukeren deg legge inn en intern opplysning i grunnlaget, avslå det og forklar ordningen med privat tillegg. Merking som «foreløpig» gjør ikke internt materiale delbart.

## Holde kunnskapen oppdatert

Kildevakten har tre moduser. Les `references/20-oppdatering-av-kunnskapsgrunnlaget.md` før `sjekk` eller `oppdater`.

| Modus | Når | Gjør |
|---|---|---|
| `status` | «Hvor fersk er skillen?» | `python scripts/kildevakt.py status`. Bare lesing, endrer ingen filer |
| `sjekk` | «Har noe endret seg?» | `python scripts/kildevakt.py sjekk-eu` og `sjekk-stortinget`, pluss kildene og søkene som står for tur. Rapporterer funn. Endrer ingen filer i pluginen og lager ingen ny versjon |
| `oppdater` | Brukeren ber om å oppdatere grunnlaget | Følger stegene i 20 på en egen gren, med kontroller og ny versjon. Ender i en PR til `main`. Ikke merge |

Velg `status` når brukeren bare spør hvor fersk skillen er, og `sjekk` når brukeren vil vite om noe er nytt. Gå bare til `oppdater` når brukeren ber om det.
