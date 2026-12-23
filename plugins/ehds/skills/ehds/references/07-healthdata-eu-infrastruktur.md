# HealthData@EU: infrastruktur og Release 9

Fila beskriver den tekniske infrastrukturen HealthData@EU slik Kommisjonen dokumenterer den i Release 9: firehjørnemodellen, komponenter, meldingstyper, protokoller, hva utgivelsen ikke dekker, og hva som er kjent om produksjonssetting. Rettsreglene om flerlandssøknad og kontaktpunkt står i `06-grenseoverskridende-tilgang.md`. Teknisk dokumentasjon er ikke rettskilde.

Søkeord: HealthData@EU, Release 9, sentralplattform, Central Platform, infrastruktur, firehjørnemodell, four-corner model, Connected Entity HealthData@EU Dispatcher, National HealthData@EU Dispatcher, Central Dispatcher, eDelivery, AS4, Domibus, Access Point, tilgangspunkt, X-API-Key, REST, SOAP, EU Login, Keycloak, Piveau, hdeu-access, hdeu-mqa, DG SANTE Test Portal, testportal, referanseimplementasjon, reference implementation, produksjonssetting, akseptansemiljø, code.europa.eu, EW-01-26-149-EN-N, art. 75 nr. 6, art. 75 nr. 8, art. 75 nr. 9

## Innhold

- Fire slags opplysninger som må holdes atskilt
- Release 9: dokumentene
- Arkitekturen: firehjørnemodellen
- Protokoller og autentisering
- Meldingstyper
- Sentralplattformens komponenter
- Nytt i Release 9
- Hva Release 9 ikke dekker
- Manglende funksjon er ikke det samme som manglende rettslig adgang
- Produksjonsstatus
- Status

## Fire slags opplysninger som må holdes atskilt

| Type | Hva det er | Eksempel | Avgjørende kilde |
|---|---|---|---|
| Lovkrav | Det forordningen og vedtatte gjennomføringsrettsakter krever | Hvert kontaktpunkt skaffer selv teknisk evne til å koble seg til [EHDS art. 75 nr. 6] | Forordningen, vedtatte rettsakter |
| Foreslått lovkrav | Utkast til gjennomføringsrettsakt | Arkitektur i tre deler [HDEU-KOM art. 3] | Utkastet. Kan endres |
| Referanseimplementasjon og spesifikasjon | Kommisjonens tekniske dokumentasjon og programvare i en bestemt utgivelse | Connected Entity Dispatcher, Domibus, AS4 | Release 9-dokumentene |
| Produksjonssetting | Om en utgivelse faktisk er i drift | Ikke bekreftet for Release 9 per 22.12.2026 | Kommisjonens egne sider og kunngjøringer |

Release 9-dokumentene sier selv at dokumentasjonen er «without prejudice to the EHDS Regulation and its implementing acts» [R9-152 kap. 1, s. 8], og at den bare gir forfatternes syn [R9-149 s. 4].

## Release 9: dokumentene

Kommisjonen (DG SANTE, Directorate R, IT-enheten) publiserte i desember 2026 «HealthData@EU Central Platform and infrastructure, and DG SANTE Test Portal Open-source Release 9» [R9-149 s. 1–4]. Utgivelsen omfatter tre leveranser: sentralplattformen (Central Platform), infrastrukturen som kobler de tilkoblede enhetene til plattformen (HealthData@EU Infrastructure), og en testportal som bare skal brukes til ende-til-ende-testing (DG SANTE Test Portal) [R9-149 s. 1; kap. 2.1, s. 9]. Programvaren og dokumentasjonen publiseres på code.europa.eu [R9-152 kap. 1, s. 8].

| Kilde-ID | Dokument | Katalognr. | DOI | Publisert |
|---|---|---|---|---|
| R9-149 | Release note (utgivelsesnotat) | EW-01-26-149-EN-N | 10.2875/4014342 | 9.12.2026 |
| R9-147 | Central Platform: objective, business requirements and use cases | EW-01-26-147-EN-N | 10.2875/4282427 | 9.12.2026 |
| R9-148 | Central Platform: architecture model and technical specification | EW-01-26-148-EN-N | 10.2875/1229874 | 9.12.2026 |
| R9-146 | Central Platform: user manual | EW-01-26-146-EN-N | 10.2875/8546261 | 11.12.2026 |
| R9-151 | Infrastructure: business requirements and use cases | EW-01-26-151-EN-N | 10.2875/6763588 | 11.12.2026 |
| R9-152 | Infrastructure: architecture model and technical specifications | EW-01-26-152-EN-N | 10.2875/5580342 | 9.12.2026 |

Datoene er publiseringsdatoene hos EUs publikasjonskontor (op.europa.eu), kontrollert 21.12.2026 [R9-146; R9-147; R9-148; R9-149; R9-151; R9-152]. Tre dokumenter til hører til utgivelsen: testrammeverket for ende-til-ende-tester (EW-01-26-150-EN-N) og to dokumenter om testportalen (EW-01-26-153-EN-N og EW-01-26-154-EN-N). De er ikke gjennomgått her. Brukerhåndboken (R9-146) er heller ikke gjennomgått.

## Arkitekturen: firehjørnemodellen

Kontaktpunktet utveksler meldinger med sentralplattformen gjennom HealthData@EU-infrastrukturen, som består av fire komponenter [R9-152 kap. 2, s. 11; R9-151 kap. 1, s. 20]:

| Komponent | Lag | Hvem drifter |
|---|---|---|
| Kontaktpunktets egne systemer | Utenfor infrastrukturen | Den tilkoblede enheten |
| Connected Entity HealthData@EU Dispatcher | Forretningslag (referanse) | Den tilkoblede enheten |
| Connected Entity eDelivery Access Point (Domibus) | Meldingslag | Den tilkoblede enheten |
| Central eDelivery Access Point (Domibus) | Meldingslag | Kommisjonen |
| Central HealthData@EU Dispatcher | Forretningslag | Kommisjonen |
| HealthData@EU Central Platform | Utenfor infrastrukturen | Kommisjonen |

Lagbetegnelsene er fra [R9-151 kap. 1, s. 20]. Driftsansvaret følger av at hver tilkoblet enhet har ansvar for egne systemer og sin forbindelse [HDEU-KOM art. 3 nr. 2] og av [EHDS art. 75 nr. 6 og 8] (Tolkning). Dokumentet illustrerer dette som en firehjørnemodell [R9-152 kap. 2, figur 1, s. 12].

**Referanseimplementasjonen er ikke obligatorisk.** Dispatcheren hos den tilkoblede enheten er i dokumentasjonen representert ved Kommisjonens referanseimplementasjon, men «this implementation is not mandatory to the Connected Entities». Hver enhet velger og utvikler en løsning som passer, og følger de felles grensekryssende reglene [R9-152 kap. 2, s. 11; R9-151 kap. 1, s. 20] {EU-INFRA-206}.

Dispatcheren lagrer alle meldinger i MongoDB før de kvitteres, og den holder transportstatus (AS4) og forretningsstatus atskilt [R9-152 kap. 2.1, s. 13; kap. 3.2, s. 17]. Begrepet «National HealthData@EU Dispatcher» er erstattet av «Connected entity HealthData@EU Dispatcher» [R9-149 kap. 1.5, s. 9]. API-stiene heter fortsatt `/national-dispatcher` for å unngå brytende endringer [R9-152 kap. 5.2, s. 38].

## Protokoller og autentisering

| Ledd | Protokoll | Autentisering | Kilde |
|---|---|---|---|
| Nasjonale systemer til Connected Entity Dispatcher | REST, basesti `/national-dispatcher` | `X-API-Key` i header | [R9-152 kap. 5.2, s. 38; kap. 5.2.1, s. 39] |
| Domibus til dispatcherens SOAP-endepunkt | SOAP 1.2 over HTTP (Domibus WS-plugin) | HTTP Basic Auth | [R9-152 kap. 5.4.1, s. 56] |
| Access Point til Access Point | AS4 over HTTP | eDelivery TLS | [R9-152 kap. 5.1, s. 35; kap. 3.1.3, s. 16] |
| Sluttbruker til sentralplattformen | Nettleser | EU Login. Keycloak validerer EU Login-tokener og bytter dem | [R9-148 kap. 3.3.3, s. 25] |

**Motstrid i kilden.** Oversiktskapitlene plasserer `X-API-Key` mellom dispatcheren og Access Point [R9-152 kap. 3.1.3, s. 16; R9-148 kap. 3.4.3, s. 28]. Detaljkapitlene knytter `X-API-Key` til dispatcherens REST-API og HTTP Basic Auth til leddet fra Domibus [R9-152 kap. 5.2 og 5.4.1]. Tabellen følger detaljkapitlene (Tolkning).

Sentralplattformen og infrastrukturen driftes i AWS-skyen [R9-148 kap. 4, s. 53].

## Meldingstyper

Sett fra den tilkoblede enheten [R9-152 kap. 5.1, tabell 14, s. 35–38]:

| Retning | Meldinger | Format |
|---|---|---|
| Ut | Datasettposter: opprett, endre, slett | RDF+XML |
| Ut | Søknadens livsløp: forhåndsvurdering, behandlingsstatus, anmodning om tilleggsopplysninger, forlenget frist, avvisning, positivt og negativt vedtak, datatillatelse, svar på endring og fornyelse, tilbakekall av tillatelse, svar på klage, resultater fra sekundærbruk | JSON |
| Ut | Toårsrapport, håndhevingstiltak, rapport | JSON |
| Inn | Søknad med vedlegg (data access application eller data request) | JSON og binærfiler |
| Inn | Søkerens svar: tilleggsopplysninger, tilbaketrekking, aksept eller avvisning av vedtak, klage, anmodning om endring eller fornyelse av tillatelse, «No Response Within Deadline» | JSON |
| Inn | Metadatakvalitetsrapport | JSON (DQV) |

Alle meldinger går som AS4 over HTTP [R9-152 kap. 5.1, s. 35–38]. Toårsrapporten inneholder blant annet antall reservasjoner (opt-outs) [R9-152 kap. 5.7.1, s. 102].

## Sentralplattformens komponenter

Sentralplattformen bygger på Piveau-Hub for katalogen og gjenbruker Kommisjonens byggeklosser EU Login, eTranslation, Interoperability Test Bed, Europa Analytics, Corporate Notification Service og eDelivery Domibus [R9-148 kap. 3.1.1–3.1.2, s. 21–22].

| Komponent | Oppgave | Kilde |
|---|---|---|
| Reverse proxy, brukergrensesnitt, CMS (Drupal) | Inngang og sider | [R9-148 kap. 3.3.2, s. 25] |
| EU Login og Keycloak | Innlogging og tilgang | [R9-148 kap. 3.3.3, s. 25] |
| Dataset Record Repository (Virtuoso) | Kataloger, datasettposter og distribusjoner. Inngang for datasettposter fra kontaktpunktene | [R9-148 kap. 3.3.4, s. 26] |
| Search (OpenSearch) | Søk | [R9-148 kap. 3.3.4, s. 26] |
| Health Data Access (`hdeu-access`, MongoDB) | Søknader og forespørsler, skjema, status og validering | [R9-148 kap. 3.3.4, s. 26] |
| Translation (eTranslation) | Oversettelse, blant annet til norsk bokmål og nynorsk | [R9-148 kap. 3.3.4, s. 26] |
| Mail, Data Upload (med ClamAV), Statistics | E-post, filer, statistikk | [R9-148 kap. 3.3.4, s. 26] |
| Metadata Quality Assessment (`hdeu-mqa`) | Metadatakvalitet. Se `10-metadata-kataloger-og-kvalitet.md` | [R9-148 kap. 3.3.4, s. 27] |
| Central Dispatcher og Central eDelivery Access Point | Infrastrukturens sentrale del | [R9-148 kap. 3.4, s. 28] |

Tre roller logger inn: Data User (søker), HDAB User (tilgangsorganets arbeidsområde) og EC Admin. Viewer er offentligheten uten innlogging [R9-147 kap. 4, s. 56].

## Nytt i Release 9

Fra utgivelsesnotatet [R9-149 kap. 1–4, s. 6–14]:

- Metadatakvalitetsindikator i EU-datasettkatalogen, foreløpig bare for datasett etter art. 51 nr. 1 bokstav a (ny modul `hdeu-mqa`).
- Forhåndsvarsel om vurderingsgebyr. Behandlingen kan fortsette uansett om betalingen er bekreftet.
- Når søkeren ikke svarer på anmodning om tilleggsopplysninger innen fristen, trekkes søknaden ikke lenger automatisk. Statusen blir «No response within deadline», og tilgangsorganet bestemmer neste steg.
- Brukere med rollen HDAB User kan ikke lenger inviteres som medarbeidere på en søknad.
- Søkeren sender registeroppføringen for resultater fra sekundærbruk til tilgangsorganet for gjennomgang før publisering.
- Toårsrapporten kan sendes maskin-til-maskin gjennom infrastrukturen.
- DG SANTE Portal er omdøpt til DG SANTE Test Portal.
- HealthDCAT-AP: ny egenskap for tiltrodd dataholder og offisielt navnerom. Se `10-metadata-kataloger-og-kvalitet.md`.

## Hva Release 9 ikke dekker

| Mangler i Release 9 | Kilde |
|---|---|
| Sikre behandlingsmiljøer: «SPE is outside the scope of this system» | [R9-147 kap. 2, s. 50] |
| Overføring av helsedata. Ingen meldingstype i infrastrukturen bærer helsedata; sentralplattformen utveksler metadata, søknader, vedtak, tillatelser og rapporter | [R9-152 kap. 5.1, s. 35–38] (Tolkning av meldingslisten) {EU-INFRA-205} |
| Reservasjon (opt-out) håndteres ikke, utover antallet i toårsrapporten | [R9-152 kap. 5.1 og 5.7.1] (Tolkning) |
| Flerlandssøknad levert til et nasjonalt HDAB (inngang 1 og 2 i art. 67 nr. 3). Bare søknad opprettet i sentralplattformen er dokumentert | [R9-151 kap. 3.4, s. 36; kap. 2, s. 22] {EU-INFRA-207} |
| Kvalitets- og nyttemerket etter art. 78. Metadatakvalitetsindikatoren er noe annet | [R9-149 kap. 1.1, s. 6]. Se `10-metadata-kataloger-og-kvalitet.md` |

Ende-til-ende-testrammeverket og dokumentene for testportalen er ikke gjennomgått her.

## Manglende funksjon er ikke det samme som manglende rettslig adgang

| Funksjon | Juridisk stilling | I Release 9 |
|---|---|---|
| SPE hos Kommisjonen for data fra flere land | Kommisjonen kan tilby det når to eller flere kontaktpunkter ber om det [EHDS art. 75 nr. 9; art. 68 nr. 8; art. 96 nr. 1 bokstav g]. Utkastet regulerer ansvarsforholdene [HDEU-KOM art. 21–23]. Se `09-personvern-ansvar-og-sikre-miljoer.md` | Ikke med. SPE er utenfor sentralplattformens omfang |
| Automatisk videresending av søknad levert nasjonalt | Påkrevd [EHDS art. 67 nr. 3]. Utkastet gir sentralplattformen oppgaven [HDEU-KOM art. 4 nr. 1 bokstav b] | Ikke dokumentert |
| Bestemte protokoller (eDelivery, AS4, Domibus) | Ikke nevnt i utkastet. Grensesnitt og protokoller legges til teknisk dokumentasjon som styringsgruppen godkjenner [HDEU-KOM art. 5 nr. 3 bokstav b; art. 6 nr. 3 bokstav a] | Brukt i referanseimplementasjonen |

At en funksjon mangler i en utgivelse, betyr bare at den ikke er levert ennå. Det sier ikke at den er forbudt eller valgt bort (Tolkning).

## Produksjonsstatus

Per 22.12.2026 er det ikke bekreftet at Release 9 er satt i produksjon {EU-INFRA-204}.

- Dokumentasjonssiden i produksjonsmiljøet viser Release 9-dokumentasjonen, med samme tekst som akseptansemiljøet [HDEU-DOK]. Det viser hvilken dokumentasjon som er publisert, ikke hvilken programvareversjon som kjører (Tolkning).
- Siden sier at plattformen er under aktiv utvikling, og at utviklingen skjer i trinnvise utgivelser som startet i september 2023 og «will finish in mid-2027 with enabling all the services requested in the EHDS Regulation» [HDEU-DOK «HealthData@EU Central Platform»].
- Søknadsskjemaene i Release 9 bygger på utkastene til maler som fantes da de ble utviklet: «These templates are provisional and are expected to undergo substantial revision as the common EHDS templates are finalised.» [HDEU-DOK «EHDS Provisional Templates»] Malene: se `05-soknad-tillatelse-og-foresporsel.md`.
- Kildekoden på code.europa.eu har commits med tittelen «Release 9» fra 11.12.2026. De 20 prosjektene hadde ingen versjonsmerker (tags) 22.12.2026. De siste endringene i startpakkene 21.12 gjaldt fortsatt Release 9 [HDEU-CODE].
- Kommisjonens EHDS-side sier ikke når HealthData@EU settes i drift [EC-EHDS].
- Kapittel IV anvendes først fra 26.3.2029 [EHDS art. 105]. Før det har en søknad gjennom plattformen ingen virkning etter EHDS (Tolkning).

## Norsk deltakelse i pilot og samarbeid

Helsedirektoratet skriver at Norge deltar i en pilot og i utviklingen av infrastrukturen. For sekundærbruk nevner siden at FHI og Helsedirektoratet deltar i praksisfellesskapet for tilgangsorganer (HDABs-CoP) og i TEHDAS2, QUANTUM og SPUHiN [HDIR-EHDS «Infrastruktur»; listen «sentrale myndighetssamarbeid på sekundærbruk av helsedata»]. Siden er sist faglig endret 31.8.2026 og lest 22.12.2026.

Deltakelse i pilot og prosjekter betyr ikke at Norge er formelt tilknyttet HealthData@EU, at noe er i produksjon, eller at noen har fått driftsansvaret for SPE i Norge (Tolkning). Tilknytning forutsetter EØS-innlemmelse og et utpekt kontaktpunkt. Se `13-norge-rettslig-status-og-lovarbeid.md`.

## Status

| Påstand | Status | Kilde | ID |
|---|---|---|---|
| Release 9 er publisert som åpen kildekode med teknisk dokumentasjon. Produksjonssetting er ikke bekreftet | Publisert desember 2026. Produksjon uavklart per 22.12.2026 | [R9-149; HDEU-CODE; HDEU-DOK] | EU-INFRA-204 |
| Helsedata går ikke gjennom sentralplattformen i Release 9. SPE er utenfor omfanget | Kilde og Tolkning, per 21.12.2026 | [R9-147 kap. 2, s. 50; R9-152 kap. 5.1] | EU-INFRA-205 |
| Referanseimplementasjonen av dispatcheren er ikke obligatorisk | Kilde, per 21.12.2026 | [R9-152 kap. 2, s. 11] | EU-INFRA-206 |
| Bare søknad opprettet i sentralplattformen er dokumentert | Kilde, per 21.12.2026 | [R9-151 kap. 3.4, s. 36] | EU-INFRA-207 |
| Teknologivalgene i Release 9 er ikke rettslige krav i utkastet om HealthData@EU | Tolkning. Utkast, ikke vedtatt | [HDEU-KOM art. 5] | EU-INFRA-208 |
