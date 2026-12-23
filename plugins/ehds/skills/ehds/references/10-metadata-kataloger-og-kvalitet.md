# Metadata, datasettkataloger og datakvalitet

Fila dekker datasettbeskrivelser og kataloger (art. 77 og 79), minimumsmetadata i gjennomføringsforordning (EU) 2026/2098 og HealthDCAT-AP, kvalitets- og nyttemerket (art. 78) med utkastet til gjennomføringsforordning, datasett med stor betydning (art. 80), og skillet mellom merket og metadatakvalitetsindikatoren i Release 9. Dataholdernes øvrige plikter står i `04-hdab-dataholdere-og-databrukere.md`.

Søkeord: metadata, datasettbeskrivelse, dataset description, datasettkatalog, dataset catalogue, nasjonal datasettkatalog, EU-datasettkatalog, EU dataset catalogue, minimumsmetadata, minimum metadata elements, HealthDCAT-AP, DCAT-AP, kontrollerte vokabularer, kvalitets- og nyttemerke, data quality and utility label, metadatakvalitetsindikator, Metadata Quality Indicator, MQA, hdeu-mqa, datasett med stor betydning, datasets of high impact, art. 77, art. 78, art. 79, art. 80, art. 60 nr. 3, 2026/2098, 32026R2098, Ares(2026)11261333, trustedHealthDataHolder

## Innhold

- Tre ting som ikke må blandes
- Datasettbeskrivelse og katalog (art. 77 og 79)
- Minimumsmetadata: gjennomføringsforordning (EU) 2026/2098
- HealthDCAT-AP
- Kvalitets- og nyttemerket (art. 78)
- Utkastet om merket (art. 78 nr. 6)
- Metadatakvalitetsindikatoren i Release 9
- Datasett med stor betydning (art. 80)
- Status

## Tre ting som ikke må blandes

| | Minimumsmetadata | Kvalitets- og nyttemerke | Metadatakvalitetsindikator (MQA) |
|---|---|---|---|
| Hva | Hvilke opplysninger en datasettbeskrivelse minst skal ha | Merke som viser kvalitet og nytte av selve datasettet | Poengsum for hvor godt *beskrivelsen* følger HealthDCAT-AP |
| Rettslig grunnlag | Art. 77 nr. 4, gjennomføringsforordning (EU) 2026/2098 | Art. 78, gjennomføringsrettsakt etter art. 78 nr. 6 (utkast) | Ingen egen hjemmel funnet. Funksjon i Kommisjonens programvare (Tolkning) |
| Hvem vurderer | Dataholderen beskriver, HDAB publiserer | Dataholderen setter merket, HDAB kan tilbakekalle | Sentralplattformen beregner automatisk |
| Status per 21.12.2026 | Vedtatt, anvendes fra 26.3.2029 | Utkast på høring | Del av publisert Release 9, bare for art. 51 nr. 1 bokstav a |
| Kilde | [GJF-2026-2098 art. 3 og 4] | [EHDS art. 78; UTK-MERKE] | [R9-149 kap. 1.1, s. 6] |

{EU-META-201} {EU-META-202} {EU-META-203}

## Datasettbeskrivelse og katalog (art. 77 og 79)

- Helsedatatilgangsorganet (health data access body, HDAB) skal gjennom en offentlig, standardisert og maskinlesbar datasettkatalog beskrive tilgjengelige datasett med metadata: kilde, omfang, hovedtrekk, art og vilkår for tilgjengeliggjøring [EHDS art. 77 nr. 1].
- Beskrivelsene i den nasjonale katalogen skal finnes på minst ett offisielt EU-språk. Katalogen til Unionens tilgangstjeneste skal finnes på alle offisielle EU-språk [EHDS art. 77 nr. 2].
- Katalogen skal gjøres tilgjengelig for de felles informasjonspunktene etter art. 8 i forordning (EU) 2022/868 (datastyringsforordningen) [EHDS art. 77 nr. 3].
- Dataholderen sender beskrivelsen til HDAB og kontrollerer minst én gang i året at den er riktig og oppdatert [EHDS art. 60 nr. 3].
- Kommisjonen etablerer en EU-datasettkatalog som kobler sammen de nasjonale katalogene og katalogene til autoriserte deltakere i HealthData@EU. Alle disse katalogene skal være offentlige [EHDS art. 79; art. 96 nr. 1 bokstav i].

I Release 9 sender det nasjonale kontaktpunktet datasettposter (opprett, endre, slett) som RDF til sentralplattformen [R9-152 kap. 5.1, s. 35]. Se `07-healthdata-eu-infrastruktur.md`.

## Minimumsmetadata: gjennomføringsforordning (EU) 2026/2098

| | |
|---|---|
| Rettsakt | Kommisjonens gjennomføringsforordning (EU) 2026/2098 av 18.9.2026, CELEX 32026R2098 |
| Hjemmel | Art. 77 nr. 4 første punktum [GJF-2026-2098 innledningen] |
| Kunngjort | EUT L 2026/2098, 21.9.2026 |
| I kraft | 11.10.2026 (20. dag etter kunngjøring) [GJF-2026-2098 art. 4] |
| Anvendes | Fra 26.3.2029 [GJF-2026-2098 art. 4] |
| Gjelder | Dataholdere, og der det er relevant autoriserte deltakere i HealthData@EU [GJF-2026-2098 art. 1 nr. 1 og 2] |
| Rammeverk | HealthDCAT-AP. Definisjonene, strukturen, kardinalitetene og de kontrollerte vokabularene i HealthDCAT-AP skal brukes [GJF-2026-2098 art. 2 og 3; vedlegget del A] |
| Frivillig tillegg | Dataholdere kan gi flere metadata enn minimum, med samme rammeverk [GJF-2026-2098 art. 1 nr. 3] |

{EU-AKT-202}

Vedlegget del B lister 27 minimumselementer [GJF-2026-2098 vedlegget del B]:

| Gruppe (Tolkning) | Elementer (engelske egenskapsnavn) |
|---|---|
| Identifikasjon og beskrivelse | Title, Description, Identifier, Keyword, Type, Health theme, Language |
| Ansvar og kontakt | Custodian, Publisher, Contact point, Health data access body |
| Tilgang og rettsgrunnlag | Access rights, Applicable legislation, Has personal data, Distribution |
| Innhold og koding | Health data category, Code values, Coding system, Conforms to, Is structured, Variables |
| Dekning og omfang | Geographical coverage, Temporal coverage, Number of records, Number of unique individuals |
| Opphav | Provenance, Was generated by |

Elementet Health data category skal bruke kategoriene i art. 51 nr. 1 bokstav a–q som kontrollert vokabular [GJF-2026-2098 vedlegget del C]. Kategoriene: se `03-virkeomrade-data-formal-og-forbud.md`.

**Versjon av HealthDCAT-AP.** Forordningen binder ikke en bestemt versjon. Vedlegget del A viser til HealthDCAT-AP slik Kommisjonen vedlikeholder og publiserer den, med fotnote til adressen `https://data.health.europa.eu/healthdcat-ap/releases/latest/` [GJF-2026-2098 vedlegget del A, fotnote 1]. Hvilken versjon som gjelder, kan dermed endre seg uten at forordningen endres (Tolkning). Fortalen sier at spesifikasjonene gis i samsvar med de operative beslutningene til organene etter art. 92 og 95 [GJF-2026-2098 fortale 5]. {EU-META-201}

## HealthDCAT-AP

HealthDCAT-AP bygger på DCAT-AP og er utviklet og vedlikeholdt av Kommisjonen for å beskrive helsedatasett for sekundærbruk [GJF-2026-2098 fortale 5]. Endringer i Release 9 [R9-149 kap. 3, s. 12]:

- Ny egenskap `healthdcatap:trustedHealthDataHolder` på den ansvarlige (custodian). Den viser om dataholderen er formelt utpekt som tiltrodd dataholder etter forordningen. Om tiltrodd dataholder: se `04-hdab-dataholdere-og-databrukere.md`.
- Offisielt navnerom `https://data.health.europa.eu/healthdcat-ap/ns/health/` erstatter det foreløpige navnerommet fra Release 8.
- En katalog valideres ikke lenger som et datasett.
- Ny verdi «Data Intermediary» i vokabularet for utgivertyper.

Per 22.12.2026 sender adressen `releases/latest/` videre til Release 9 av HealthDCAT-AP [HEALTHDCAT-AP]. Release 9-spesifikasjonen har status «European Commission Draft Specification published at 2026-05» [HEALTHDCAT-AP]. Endringsloggen oppgir at `trustedHealthDataHolder` er obligatorisk (kardinalitet 1, verdi sann eller usann) og viser til art. 72 nr. 2 og 7 [HEALTHDCAT-AP endringslogg «Trusted Health Data Holder»]. Det betyr at 2026/2098 i dag viser til et utkast til spesifikasjon som fortsatt kan endres (Tolkning). Utkastet om kvalitets- og nyttemerket viser i stedet til Release 8 (se nedenfor).

## Kvalitets- og nyttemerket (art. 78)

| Regel | Kilde |
|---|---|
| Datasett kan få et EU-merke for datakvalitet og nytte (data quality and utility label), satt av dataholderen | [EHDS art. 78 nr. 1] |
| Datasett som er samlet inn og behandlet med støtte fra offentlig finansiering i EU eller nasjonalt, **skal** ha merket | [EHDS art. 78 nr. 2] {EU-META-202} |
| Merket dekker, der det er relevant: dokumentasjon, teknisk kvalitet, modenhet i kvalitetsstyringen, dekning, tilgang og levering, og endringer i datasettet | [EHDS art. 78 nr. 3 bokstav a–f] |
| Dataholderen gir HDAB nok dokumentasjon til å kontrollere at merket er riktig | [EHDS art. 60 nr. 4] |
| Har HDAB grunn til å tro at merket er feil, skal det vurdere datasettet og tilbakekalle merket hvis kravene ikke er oppfylt | [EHDS art. 78 nr. 4] |
| Kommisjonen kan endre elementene ved delegert rettsakt. Ingen slik rettsakt eller initiativ er funnet per 23.12.2026 | [EHDS art. 78 nr. 5; art. 97; HYS] {EU-META-204} |
| Kommisjonen skal innen 26.3.2027 fastsette utseende og tekniske spesifikasjoner ved gjennomføringsrettsakt. Rettsakten anvendes fra 26.3.2029 | [EHDS art. 78 nr. 6; art. 105] |

Merket gjelder i EU når kapittel IV anvendes (26.3.2029) [EHDS art. 105]. I Norge gjelder det ikke før EØS-innlemmelse og norsk gjennomføring.

## Utkastet om merket (art. 78 nr. 6)

Kommisjonen la 2.12.2026 fram utkast til gjennomføringsforordning om merkets utseende og tekniske spesifikasjoner, Ares(2026)11261333, med hjemmel i art. 78 nr. 6 [UTK-MERKE s. 1–2]. Høringsperioden på «Have your say» løper fra 2.12.2026 til 4.1.2027 [HYS initiativ 18853]. Utkastet er ikke vedtatt per 23.12.2026. EHDS-komiteen planlegger avstemning 28.–29.1.2027 [KOMITE-REF pkt. 7 og 12, s. 3–4]. {EU-AKT-208}

| Tema | Innhold i utkastet | Kilde |
|---|---|---|
| Plikt | Dataholdere skal sette merket på datasett med offentlig finansiering av innsamling og behandling. Andre datasett kan få merket frivillig | [UTK-MERKE art. 3 nr. 1 og 2, s. 5] |
| Avgrensning | Fortalen nevner forskning og registre som eksempler på finansiering som omfattes, men ikke tilfeller der innsamlingen er tilfeldig i forhold til det som ble finansiert, som helsehjelp | [UTK-MERKE fortale 1, s. 2] |
| Oppbygging | Kategorier, dimensjoner og målinger. Metodikk og formler står i vedlegg I og II | [UTK-MERKE art. 2 og art. 3 nr. 3, s. 4–5] |
| Poengsum | Bare kategoriene dokumentasjon, teknisk kvalitet, dekning og tilgang og levering inngår i totalsummen. Modenhet i kvalitetsstyringen og endringer i datasettet vises som egne nivåer | [UTK-MERKE fortale 5, s. 3] |
| Utseende | Solstrålediagram (sunburst chart) og en stjerneskala fra én til fem stjerner | [UTK-MERKE fortale 6, s. 3] |
| Levering | Dataholderen gir HDAB strukturerte poeng og nivåer per måling sammen med datasettbeskrivelsen | [UTK-MERKE art. 3 nr. 5, s. 5] |
| Vedlikehold | Kontroll minst årlig. Merket dateres og får versjons- eller utgivelsesnummer | [UTK-MERKE art. 3 nr. 7, s. 5] |
| Metadata | HealthDCAT-AP skal brukes og videreutvikles for å vise merkets målinger. Fotnoten viser til Release 8 av HealthDCAT-AP | [UTK-MERKE fortale 7 og fotnote 2, s. 3] |
| Anvendelse | Fra 26.3.2029 | [UTK-MERKE art. 4, s. 5] |

Vedleggene til utkastet (22 sider) er ikke gjennomgått her.

## Metadatakvalitetsindikatoren i Release 9

Release 9 innførte en metadatakvalitetsindikator (Metadata Quality Indicator) i EU-datasettkatalogen. Den vurderer datasettbeskrivelser mot kravene i HealthDCAT-AP, og den dekker foreløpig bare datasett i kategorien elektroniske pasientjournaldata etter art. 51 nr. 1 bokstav a [R9-149 kap. 1.1, s. 6] {EU-META-203}.

- Indikatoren vises som en poengsum av 100 og en vurdering: «Sufficient», «Good» eller «Excellent» [R9-147 kap. 6.32, s. 168–169].
- Poengsummen er delt i fire dimensjoner: Findability, Accessibility, Interoperability og Reusability [R9-147 kap. 6.32, s. 170].
- Gjennomsnittlig metadatakvalitet per HDAB og per katalog vises på siden «Reports and Monitoring» [R9-149 kap. 1.1, s. 6].
- Modulen `hdeu-mqa` beregner resultatene og sender kvalitetsrapporter til kontaktpunktene gjennom dispatcheren [R9-148 kap. 3.3.4, s. 27]. Kontaktpunktet mottar dem som meldingstypen Metadata Quality Evaluation Report (JSON, DQV) [R9-152 kap. 5.1, s. 38].

Indikatoren måler beskrivelsen, ikke dataene. Den er ikke kvalitets- og nyttemerket etter art. 78, og den er ikke et rettslig krav (Tolkning, se tabellen øverst).

## Datasett med stor betydning (art. 80)

Kommisjonen **kan** ved gjennomføringsrettsakter fastsette minimumsspesifikasjoner for datasett med stor betydning for sekundærbruk (datasets of high impact) [EHDS art. 80]. Ingen slik rettsakt eller initiativ er funnet per 23.12.2026 [HYS]. Se `08-eu-styring-og-rettsakter.md`.

## Status

| Påstand | Status | Kilde | ID |
|---|---|---|---|
| Minimumsmetadata etter (EU) 2026/2098: 27 elementer i HealthDCAT-AP, uten fast versjon | Vedtatt 18.9.2026, i kraft 11.10.2026, anvendes fra 26.3.2029 | [GJF-2026-2098 art. 3 og 4; vedlegget] | EU-META-201 |
| Kvalitets- og nyttemerke er påkrevd for offentlig finansierte datasett | Vedtatt i EU, anvendes fra 26.3.2029 | [EHDS art. 78 nr. 2; art. 105] | EU-META-202 |
| Release 9s metadatakvalitetsindikator er ikke kvalitets- og nyttemerket | Kilde og Tolkning, per 21.12.2026 | [R9-149 kap. 1.1, s. 6; EHDS art. 78] | EU-META-203 |
| Ingen delegert rettsakt etter art. 78 nr. 5 | Ikke funnet per 23.12.2026 | [HYS] | EU-META-204 |
| Utkast om merkets utseende og spesifikasjoner | Utkast på høring til 4.1.2027 | [UTK-MERKE; HYS initiativ 18853] | EU-AKT-208 |
