# Kilder, merking og deling

Regler for hvordan kunnskapsgrunnlaget er merket, hvilke kilder som veier tyngst, og hva som kan deles. Gjelder alle referansene, påstandsregisteret og modellen.

Søkeord: kilde, kildehierarki, status, beslutningsstatus, implementasjonsstatus, rettsaktstatus, belegg, påstand, deling, privat tillegg, lokal kunnskap

## Innhold

- Kildemerker og påstands-ID-er
- Statusfeltene
- Kildeautoritet
- Datoer
- Deling og privat tillegg
- Skriveregler

## Kildemerker og påstands-ID-er

**Kildemerke:** `[<kilde-ID> <plassering>]`, rett etter setningen, punktet eller i en egen kolonne. Kilde-ID-ene står i `lookup/knowledge-basis.json` med tittel, adresse, dokumentdato, kontrolldato og SHA-256.

| Dokumenttype | Plassering |
|---|---|
| EU-rettsakt | Artikkel, nummer og bokstav: `[EHDS art. 67 nr. 2 bokstav a]`. Fortale: `[EHDS fortale 52]` |
| Norsk lov eller forskrift | Paragraf og ledd: `[HRL § 19 e første ledd]` |
| Høringsnotat, proposisjon | Punkt og side: `[HN pkt. 7.1.3.3, s. 98]` |
| Rådsdokument | Sak og side eller lysbilde: `[PR-2026-10-08 sak 37/26, s. 6]` |
| Teknisk dokument | Kapittel og side: `[R9-148 kap. 3.5.1, s. 40]` |
| Nettside | Avsnittsoverskrift: `[FHI-ROLLE «FHI er koordinerende helsedatatilgangsorgan»]`. Kontrolldatoen står i registeret |

Henvis aldri til linjenumre i lokale tekstuttrekk. Kildedokumentene ligger ikke i repoet.

**Påstands-ID:** `{NO-ORG-001}`. Sentrale påstander om status, beslutninger og ansvar, og regler modellen bygger på, står i `lookup/paastander.json` med alle statusfeltene. Referansene viser til ID-en der påstanden brukes. Modellelementer og relasjoner viser til de samme ID-ene. Sporingen går slik:

kilde → påstand → referanse → modellelement → visning → presentasjon

Prefiksene er `EU-` og `NO-`, deretter område: `LOV` (rettslig status), `TID` (frister), `ACCESS` (tilgang og søknad), `PERS` (personvern og SPE), `INFRA` (HealthData@EU), `AKT` (rettsakter), `META` (metadata), `STYR` (styring), `DAG` (dagens ordning), `SPOR` (spor og kanaler), `ORG` (organisering), `LOS` (løsninger), `INNB` (innbyggertjenester).

## Statusfeltene

En påstand kan ha flere uavhengige statuser. FHI kan for eksempel ha besluttet å utvikle et system (beslutningsstatus) som ennå ikke er i bruk (implementasjonsstatus).

**Beslutningsstatus**

| Verdi | Betyr |
|---|---|
| Gjeldende | Slik er det nå, etter gjeldende rett eller praksis |
| Besluttet | Vedtatt eller formelt utpekt, men ikke nødvendigvis i kraft eller innført |
| Forslag | Foreslått eller anbefalt, ikke vedtatt. En anbefaling som er «tatt til orientering», er fortsatt et forslag |
| Plan | Plan eller konsept uten kjent gjennomføringsbeslutning |
| Åpent | Ikke avklart |

**Implementasjonsstatus** (bare løsninger og tjenester, ellers tom): I bruk · Delvis innført · Under utvikling · Må etableres · Uavklart.

**Rettsaktstatus** (bare EU-rettsakter): Utkast · På høring · Vedtatt · I kraft · Anvendelig. Oppgi datoene. En forordning kan være i kraft og likevel ikke anvendelig. EHDS trådte i kraft 25.3.2025 og anvendes trinnvis fra 26.3.2027 `[EHDS art. 105]`.

**Belegg:** Kilde (lest i kilden, med plassering) eller Tolkning (egen slutning eller forklaring, merket som det). Det offentlige grunnlaget har ikke andre beleggstyper.

**Virkeområde:** EU, EØS eller Norge. Det som gjelder i EU, gjelder ikke i Norge før rettsakten er innlemmet i EØS-avtalen og gjennomført i norsk rett.

**Statusløft krever beslutningsdokument.** Forslag eller Plan blir Besluttet bare når selve vedtaket er lest: lov, forskrift, tildelingsbrev, formell utpeking eller referat som sier at beslutningen er tatt. Nyhetssaker, presentasjoner og høringsnotater løfter ikke status.

## Kildeautoritet

Hvilken kilde som avgjør, kommer an på spørsmålet. En høyere rangert kilde vinner ikke automatisk utenfor sitt område.

| Spørsmål | Avgjørende kilde |
|---|---|
| Rettslige krav i EU | Forordningen og vedtatte gjennomføringsrettsakter (EUR-Lex/Cellar). Juridiske metadata framfor nettsider |
| Rettslige krav i Norge | Lov og forskrift (Lovdata), lovvedtak, proposisjon |
| Hva som er foreslått | Høringsnotat, utkast til rettsakt |
| Oppdrag og utpeking | Tildelingsbrev og formelle beslutninger fra departementet |
| Hva et råd har behandlet | Rådets sakspapirer og referat |
| Teknisk funksjonalitet | Den aktuelle utgivelsen av HealthData@EU. Teknisk dokumentasjon er ikke rettskilde |
| Praksis og tall | Ansvarlig virksomhets egne sider og rapporter |

Sekundærkilder (artikler, foredrag, annoterte tekster) brukes bare som ledetråd, aldri som eneste kilde for en regel, frist eller beslutning. Er kilder på samme område uenige, gjengis begge, og saken føres i `references/18-apne-sporsmal-og-beslutninger.md`.

## Datoer

| Felt | Betyr |
|---|---|
| `documentDate` | Dokumentets egen dato |
| `checkedAt` | Når innholdet sist ble kontrollert mot kilden for kunnskapsgrunnlaget. Kan være nyere enn `knowledgeDate`, men aldri fram i tid |
| `effectiveFrom` | Når en regel eller endring får virkning |
| `asOf` | Datoen en statusopplysning gjelder for («per 21.12.2026») |
| `knowledgeDate` | Siste samlede faglige gjennomgang av hele grunnlaget |

Statusopplysninger skal alltid ha «per <dato>» i teksten. En mislykket kontroll gjør aldri grunnlaget nyere.

## Deling og privat tillegg

Dette grunnlaget er offentlig og bygger bare på offentlige kilder. Opplysninger fra prosjekter, interne notater og private repoer hører ikke hjemme her, selv om de er riktige.

Eieren kan ha et **privat tillegg** utenfor repoet. Skillen bruker det bare når brukeren peker på det i økten. Formatet er en mappe med `lokale-paastander.json` (samme felter som `lookup/paastander.json`, pluss `deling` og `opphav`) og eventuelle notater. Beleggstypene der er Prosjektopplysning, Intern dokumentasjon, Føring og Arbeidsantakelse.

| Modus | Tillatt grunnlag |
|---|---|
| Offentlig (standard) | Offentlige kilder og merkede tolkninger |
| Intern | I tillegg privat tillegg, når brukeren har pekt på det |
| Ekstern, særskilt godkjent | Offentlig grunnlag og konkret godkjente lokale opplysninger |

Regler for privat tillegg:

1. Lokal kunnskap legges aldri inn i dette repoet og sendes aldri til nettsøk, eksterne diagramtjenester eller offentlige CI-jobber.
2. Merking som «foreløpig» gir ingen tillatelse til å dele internt materiale.
3. Når en offentlig kilde bekrefter en lokal opplysning, kan opplysningen legges inn her med den offentlige kilden som belegg.
4. Motstrid mellom lokale og offentlige opplysninger legges fram for brukeren, ikke avgjøres stille.
5. Før noe leveres eksternt, kontrolleres også foredragsnotater, diagramkilder, kommentarer, skjulte lysbilder og filmetadata.

## Skriveregler

- Norsk bokmål og klarspråk. Engelsk EU-term i parentes første gang begrepet brukes i en fil.
- Artikler skrives på norsk lovteknisk måte: art. 67 nr. 2 bokstav a. Datoer i løpende tekst skrives 26.3.2029, i JSON 2029-03-26.
- Ordrette sitater står i «» og er kontrollert tegn for tegn mot kilden. Parafraser står uten anførselstegn.
- Ingen personnavn. Bruk roller og virksomheter.
- Finn aldri på artikkelnumre, datoer eller beslutninger. Mangler belegg, skriv Åpent eller «ikke funnet i kildene».
