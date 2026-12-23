# Personvern, behandlingsansvar og sikre behandlingsmiljøer

Personvernsiden av sekundærbruk etter EHDS. Fila dekker forholdet til personvernforordningen (GDPR) art. 6, 9 og 89, datatilsynsmyndighetene (art. 65), dataminimering, anonymisering og pseudonymisering (art. 66), sikre behandlingsmiljøer (art. 73 og utkastet etter art. 73 nr. 5), og hvem som er behandlingsansvarlig og databehandler (art. 74 og art. 75 nr. 9–10). Reservasjonsretten står i `17-innbyggerrettigheter-og-tjenester.md`, lagring i EU og tredjeland i `12-internasjonal-tilgang-og-tredjeland.md`, og teknisk HealthData@EU i `07-healthdata-eu-infrastruktur.md`.

Søkeord: GDPR, personvernforordningen, behandlingsgrunnlag, art. 6, art. 9, art. 89, særlige kategorier, behandlingsansvarlig, controller, databehandler, processor, felles behandlingsansvar, joint controllers, art. 74, art. 75 nr. 9, art. 75 nr. 10, pseudonymisering, anonymisering, koblingsnøkkel, trusted third party, sikkert behandlingsmiljø, secure processing environment, SPE, staging environment, mottaksområde, instans, utdata, eksportkontroll, logg, Datatilsynet, art. 65, art. 66, art. 73, UTK-SPE, Ares(2026)10903532

## Innhold

- EHDS og GDPR
- Datatilsynsmyndighetene (art. 65)
- Dataminimering, anonymisering og pseudonymisering (art. 66)
- Sikkert behandlingsmiljø i forordningen (art. 73)
- Utkastet om sikre behandlingsmiljøer (UTK-SPE)
- Behandlingsansvar (art. 74 og art. 75 nr. 9–10)
- Norge
- Status for sentrale påstander

## EHDS og GDPR

EHDS presiserer og utfyller rettighetene i GDPR ved primær- og sekundærbruk av personlige elektroniske helsedata [EHDS art. 1 nr. 2 bokstav a]. Forordningen berører ikke GDPR [EHDS art. 1 nr. 3]. Mer om forholdet til annet regelverk står i `01-ehds-oversikt-og-tidslinje.md`.

GDPR art. 6 krever behandlingsgrunnlag. Art. 9 forbyr som hovedregel behandling av blant annet helseopplysninger og genetiske opplysninger, med unntakene i art. 9 nr. 2 [GDPR art. 6 nr. 1; art. 9 nr. 1–2]. Fortalen til EHDS forklarer hvordan grunnlagene fordeler seg ved sekundærbruk [EHDS fortale 52]. {EU-PERS-001}

| Aktør | GDPR art. 6 | GDPR art. 9 | Kilde |
|---|---|---|---|
| Dataholder (health data holder), som gjør data tilgjengelig for HDAB | Rettslig forpliktelse, art. 6 nr. 1 bokstav c. Grunnlaget for den opprinnelige behandlingen, for eksempel helsehjelp, berøres ikke | Art. 9 nr. 2 bokstav i og j | EHDS fortale 52 |
| Helsedatatilgangsorgan (health data access body, HDAB) | Oppgave i allmennhetens interesse, art. 6 nr. 1 bokstav e | Kravene i art. 9 nr. 2 bokstav g–j, etter hva som er aktuelt | EHDS fortale 52 |
| Databruker (health data user) | Må selv vise et grunnlag i art. 6. Ifølge fortalen krever sekundærbruk et av grunnlagene i bokstav a, c, e eller f | Bygger databrukeren på art. 6 nr. 1 bokstav e eller f, skal EHDS gi garantiene som art. 9 nr. 2 krever | EHDS fortale 52; art. 67 nr. 4; art. 68 nr. 1 bokstav c; art. 69 nr. 2 bokstav f |

Ifølge fortalen kan medlemsstatene ikke lenger opprettholde eller innføre flere vilkår etter GDPR art. 9 nr. 4 for sekundærbruk etter EHDS. Det gjelder også krav om samtykke. Unntaket er strengere tiltak og ekstra garantier som forordningen selv åpner for [EHDS fortale 52]. For overføring av personopplysninger til tredjeland åpner art. 90 uttrykkelig for nasjonale vilkår etter art. 9 nr. 4. Se `12-internasjonal-tilgang-og-tredjeland.md`.

**GDPR art. 89.** EHDS viser ikke uttrykkelig til GDPR art. 89 (søk i forordningsteksten 21.12.2026). Koblingen går gjennom GDPR art. 9 nr. 2 bokstav j, som fortale 52 nevner. Den bestemmelsen krever at behandling for forskning og statistikk skjer i samsvar med art. 89 nr. 1 [GDPR art. 9 nr. 2 bokstav j]. Art. 89 nr. 1 krever tiltak for dataminimering, nevner pseudonymisering som mulig tiltak, og krever at formålet nås uten identifikasjon når det er mulig [GDPR art. 89 nr. 1]. Tolkning: EHDS art. 66 bygger på samme rekkefølge, med anonyme data først og pseudonyme data bare når det trengs. Om nasjonale unntak fra de registrertes rettigheter etter art. 89 nr. 2 virker inn på behandling etter EHDS, er ikke vurdert her.

GDPR gjelder som lov i Norge gjennom EØS-avtalen og personopplysningsloven [POL § 1]. EHDS gjelder ikke i Norge før forordningen er innlemmet i EØS-avtalen og gjennomført. Se `13-norge-rettslig-status-og-lovarbeid.md`.

## Datatilsynsmyndighetene (art. 65)

- Tilsynsmyndighetene etter GDPR har tilsyn med og håndhever reservasjonsretten etter art. 71. De kan ilegge overtredelsesgebyr opp til beløpene i GDPR art. 83 [EHDS art. 65 første ledd]. {EU-PERS-002}
- Tilsynsmyndighetene og HDAB skal samarbeide om håndhevingen der det er relevant, innenfor hver sin kompetanse. Relevante bestemmelser i GDPR gjelder tilsvarende [EHDS art. 65 annet ledd].
- Ifølge fortalen er tilsynsmyndighetene de eneste som håndhever GDPR. HDAB skal informere dem om sanksjoner og om mulige problemer med behandlingen [EHDS fortale 65].
- Finner HDAB et mulig brudd på GDPR, skal tilsynsmyndigheten varsles straks [EHDS art. 63 nr. 2 annet ledd]. Klager om reservasjonsretten sendes videre til tilsynsmyndigheten [EHDS art. 81 nr. 4]. Se `11-gebyrer-klage-og-handheving.md`.
- I Norge er Datatilsynet tilsynsmyndighet etter GDPR [POL § 20].

Selve reservasjonsretten står i `17-innbyggerrettigheter-og-tjenester.md`.

## Dataminimering, anonymisering og pseudonymisering (art. 66)

| Regel | Kilde | ID |
|---|---|---|
| Tilgang bare til data som er adekvate, relevante og begrenset til det formålet krever, og i tråd med tillatelsen | EHDS art. 66 nr. 1 | {EU-PERS-003} |
| Data gis anonymisert når formålet kan nås med anonyme data | EHDS art. 66 nr. 2 | {EU-PERS-003} |
| Pseudonymiserte data gis bare når databrukeren godt nok har vist at formålet ikke kan nås med anonyme data | EHDS art. 66 nr. 3; art. 68 nr. 1 bokstav c | {EU-PERS-003} |
| Opplysningene som trengs for å reversere pseudonymiseringen, skal bare være tilgjengelige for HDAB eller en enhet som er «trusted third party» etter nasjonal rett | EHDS art. 66 nr. 3 | {EU-PERS-004} |
| Databrukeren skal ikke reidentifisere eller forsøke å reidentifisere personer | EHDS art. 61 nr. 3 | |

Fortalen sier også dette [EHDS fortale 72]:

- Data bør pseudonymiseres eller anonymiseres så tidlig som mulig i prosessen.
- Både HDAB og dataholderen kan pseudonymisere og anonymisere. Som behandlingsansvarlige kan de sette oppgavene ut til databehandlere.
- HDAB skal bruke teknikker og standarder på høyeste nivå, slik at databrukerne i størst mulig grad ikke kan reidentifisere personer.

Etter fortalen bygger sekundærbruk på pseudonymiserte eller anonymiserte data [EHDS fortale 53]. Pseudonymisering betyr i GDPR at opplysningene ikke kan knyttes til en person uten tilleggsopplysninger som oppbevares atskilt [GDPR art. 4 nr. 5].

**Hvem kan utføre arbeidet?** Kommisjonens fagavdeling beskriver at dataholderen kan utføre hele eller deler av pseudonymiseringen, og at tilgangsorganet har det overordnede ansvaret for at den er forsvarlig. Dette er foreløpig, ikke-bindende veiledning [EC-FAQ innledning, s. 6 og spørsmål 49, s. 46].

**Hvem kan ha nøkkelen?** Etter art. 66 nr. 3 er det bare tilgangsorganet eller en betrodd tredjepart etter nasjonal rett [EHDS art. 66 nr. 3]. At dataholderen utfører arbeidet, gir ikke i seg selv rett til å beholde nøkkelen (Tolkning). Den konkrete organiseringen er fortsatt åpen.

Reidentifisering kan gi overtredelsesgebyr [EHDS art. 64 nr. 5 bokstav c]. Se `11-gebyrer-klage-og-handheving.md`. Den foreslåtte norske koblingsnøkkeltjenesten står i `16-norge-malbilde-losninger-og-ansvar.md`.

## Sikkert behandlingsmiljø i forordningen (art. 73)

HDAB skal gi tilgang etter en datatillatelse bare gjennom et sikkert behandlingsmiljø (secure processing environment, SPE) [EHDS art. 73 nr. 1]. {EU-PERS-005} En statistikkforespørsel gir ikke tilgang til et SPE, bare et anonymt svar. Se `05-soknad-tillatelse-og-foresporsel.md`.

SPE-et skal særlig oppfylle disse sikkerhetstiltakene [EHDS art. 73 nr. 1 bokstav a–f]:

- tilgang bare for autoriserte fysiske personer som står i tillatelsen
- tiltak på høyeste nivå mot uautorisert lesing, kopiering, endring eller fjerning
- bare et begrenset antall identifiserbare personer kan legge inn, se på, endre eller slette data
- individuelle og unike brukeridentiteter, slik at brukere bare får tilgang til data tillatelsen dekker
- identifiserbare logger over tilgang og aktiviteter så lenge det trengs for revisjon. Tilgangslogger skal lagres i minst ett år
- kontroll og overvåking av at sikkerhetstiltakene følges

Videre gjelder dette:

- **Opplasting og nedlasting:** HDAB skal sørge for at dataholderen kan laste opp data i formatet tillatelsen angir, og at databrukeren får tilgang til dem i SPE-et. HDAB skal gå gjennom hver forespørsel om nedlasting, slik at bare ikke-personlige data kan lastes ned. Det inkluderer data i anonymisert statistisk format [EHDS art. 73 nr. 2]. {EU-PERS-005}
- **Revisjon:** SPE-et skal revideres jevnlig, også av tredjeparter, og mangler skal rettes [EHDS art. 73 nr. 3].
- **Dataaltruisme:** SPE-er hos anerkjente dataaltruismeorganisasjoner skal oppfylle de samme tiltakene [EHDS art. 73 nr. 4].
- **Gjennomføringsrettsakt:** Kommisjonen skal innen 26.3.2027 fastsette tekniske, organisatoriske og andre krav til SPE-er [EHDS art. 73 nr. 5]. Rettsakten anvendes fra 26.3.2029 [EHDS art. 105].
- **Tredjepart som drifter SPE:** Gjelder GDPR art. 28, og kapittel V der det er aktuelt. HDAB eller dataholderen skal hele tiden ha kontroll over tilgangen [EHDS fortale 77].
- **Andre SPE-er:** En tiltrodd dataholder må kunne tilby et SPE som oppfyller art. 73 [EHDS art. 72 nr. 2 bokstav a]. Kommisjonen kan tilby et SPE for data fra flere land [EHDS art. 75 nr. 9].

Hva Release 9 av HealthData@EU dekker, står i `07-healthdata-eu-infrastruktur.md`.

## Utkastet om sikre behandlingsmiljøer (UTK-SPE)

**Status per 23.12.2026.** Kommisjonen publiserte et utkast til gjennomføringsforordning etter art. 73 nr. 5 den 23.11.2026, med referanse Ares(2026)10903532. Fristen for innspill gikk ut 21.12.2026, og det var da kommet 95 innspill. Planlagt vedtak er 1. kvartal 2027. Komiteen planlegger avstemning 28.–29.1.2027 dersom EDPS gir innspill i tide [HYS initiativ 17192] [KOMITE-REF pkt. 6 og 12, s. 2 og 4]. Utkastet er ikke vedtatt eller godkjent av Kommisjonen [UTK-SPE s. 1]. Ifølge utkastet anvendes reglene fra 26.3.2029 [UTK-SPE art. 23]. {EU-PERS-006}

Alt i denne delen er **Utkast**, ikke vedtatt tekst. Nummereringen i utkastet er ufullstendig. Art. 2 begynner på nr. 2, art. 8 har nr. 4 og 5, og art. 18 har nr. 8–11. Henvisningene nedenfor følger utkastet.

**Hovedflyten i utkastet:**

1. Det lages en egen instans (instance) for hver datatillatelse, isolert fra andre instanser og nettverk [UTK-SPE art. 2 nr. 4; art. 3].
2. Dataholdere og databrukere importerer artefakter, for eksempel data, kode og modeller, til et eget mottaksområde (staging environment) i SPE-et [UTK-SPE art. 2 nr. 5–6; art. 4 nr. 1].
3. I mottaksområdet kontrollerer HDAB, den tiltrodde dataholderen eller Unionens tilgangstjeneste at artefaktene samsvarer med tillatelsen. De reduserer risiko og klargjør dataene, også ved pseudonymisering og anonymisering [UTK-SPE art. 4 nr. 2 bokstav a–c].
4. Deretter laster de dataene inn i instansen [UTK-SPE art. 4 nr. 3]. Dataholdere og databrukere har ikke tilgang til mottaksområdet utover å importere, og ser ingen data der. Dette gjelder ikke tiltrodde dataholdere når de utfører oppgaver etter art. 72 nr. 6 [UTK-SPE art. 4 nr. 4].
5. Før databrukeren får tilgang, kontrolleres det at instansen samsvarer med tillatelsen. Bare autoriserte personer får tilgang [UTK-SPE art. 5].
6. Eksport krever godkjenning. Verktøy, automatiske eller manuelle, skal kontrollere at utdataene bare inneholder ikke-personlige data [UTK-SPE art. 7].
7. Når tillatelsen utløper eller tilbakekalles, stenges tilgangen automatisk, og instansen slettes innen seks måneder [UTK-SPE art. 8].

**Andre krav i utkastet:**

| Krav | Kilde |
|---|---|
| Kravene gjelder alle SPE-er etter EHDS, enten HDAB, en tiltrodd dataholder, Unionens tilgangstjeneste eller en tredjepartsoperatør drifter dem | UTK-SPE fortale 2; art. 1 |
| Hver instans skal minst ha generelle verktøy for databehandling og statistikk, og verktøy for samarbeid | UTK-SPE art. 6 |
| Ved tredjepartsoperatør kreves skriftlig avtale. HDAB, den tiltrodde dataholderen eller tjenesten er fortsatt ansvarlig for at kravene oppfylles | UTK-SPE art. 9 nr. 4 |
| Rollebasert tilgang avledet av tillatelsen, minste privilegium, og sterk autentisering etter eIDAS art. 3 nr. 51. Europeisk lommebok for digital identitet skal støttes | UTK-SPE art. 10; fortale 7 |
| Styringssystem for informasjonssikkerhet, risikovurderinger og beredskap. Fysiske lagringssteder skal dokumenteres | UTK-SPE art. 11 |
| Kryptering av data som lagres og overføres. Ingen dataoverføring mellom instanser uten at tillatelsen tillater det | UTK-SPE art. 13 |
| Krav til API, fjernskrivebord og satsvis kjøring | UTK-SPE art. 14 |
| Logger som avslører manipulasjon. Logger lagres i fem år eller ett år etter at tillatelsen utløper, det som er kortest | UTK-SPE art. 16 |
| Interne og eksterne revisjoner. Ekstern revisjon minst hvert fjerde år, og for tredjepartsoperatører 12 måneder etter driftsstart | UTK-SPE art. 17 |
| Fødererte SPE-er: analyse uten at kildedata flyttes mellom instanser. Krever felles datamodeller og skriftlig styringsavtale | UTK-SPE art. 18–20 |
| EHDS-styret skal godkjenne et rammeverk for å kontrollere at kravene etterleves | UTK-SPE art. 21 |

Tolkning: Forordningen krever at tilgangslogger lagres i minst ett år [EHDS art. 73 nr. 1 bokstav e]. Utkastet angir fem år eller ett år etter at tillatelsen utløper, det som er kortest, men sier ikke når femårsperioden begynner [UTK-SPE art. 16 nr. 4]. Ifølge utkastet utfører HDAB en oppgave i allmennhetens interesse når den går inn i SPE-et for å føre tilsyn [UTK-SPE fortale 9].

## Behandlingsansvar (art. 74 og art. 75 nr. 9–10)

Den samme aktøren kan ha ulike roller i ulike behandlingsoperasjoner. Det gjelder særlig HDAB. Rollene må derfor fastsettes for hver behandlingsoperasjon, ikke for hver aktør [EHDS fortale 79]. GDPR definerer behandlingsansvarlig (controller) som den som bestemmer formål og midler, og databehandler (processor) som den som behandler opplysninger på vegne av den behandlingsansvarlige [GDPR art. 4 nr. 7–8].

| Behandlingsoperasjon | Behandlingsansvarlig | Databehandler | Kilde | ID |
|---|---|---|---|---|
| Dataholderen gjør etterspurte personopplysninger tilgjengelige for HDAB | Dataholder | Ikke angitt | EHDS art. 74 nr. 1 første ledd | {EU-PERS-007} |
| HDAB utfører sine oppgaver, for eksempel mottak, sammenstilling, klargjøring, pseudonymisering og anonymisering (art. 57 nr. 1 bokstav b) | HDAB | HDAB kan sette oppgaver ut til databehandlere | EHDS art. 74 nr. 1 annet ledd; fortale 72 | {EU-PERS-007} |
| Databrukerens behandling i SPE-et etter datatillatelse | Databruker | HDAB, når den tilbyr data gjennom SPE-et | EHDS art. 74 nr. 1 tredje ledd; fortale 79 | {EU-PERS-008} |
| Behandlingen som lager svaret på en godkjent statistikkforespørsel | Databruker ifølge artikkelen (motstrid med fortale 72, se nedenfor) | HDAB | EHDS art. 74 nr. 1 tredje ledd; fortale 79 | {EU-PERS-008} |
| Tiltrodd dataholder tilgjengeliggjør data for databrukeren (art. 72 nr. 6) | Tiltrodd dataholder | Ikke angitt | EHDS art. 74 nr. 2 | {EU-PERS-009} |
| Tiltrodd dataholder tilbyr data gjennom SPE | Databruker | Tiltrodd dataholder | EHDS art. 74 nr. 2 | {EU-PERS-009} |
| Behandling i Kommisjonens SPE for data fra flere land | Nasjonale kontaktpunkter eller autoriserte deltakere som legger data inn, som felles behandlingsansvarlige | Kommisjonen | EHDS art. 75 nr. 9 | {EU-PERS-010} |
| Behandling i HealthData@EU der kontaktpunktene er involvert | Nasjonale kontaktpunkter for sekundærbruk, som felles behandlingsansvarlige | Kommisjonen. HDABs oppgaver før og etter berøres ikke | EHDS art. 75 nr. 8 og 10 | {EU-PERS-010} |
| Tredjepart drifter SPE på vegne av HDAB eller dataholder | HDAB eller dataholder (Tolkning) | Tredjepartsoperatøren. GDPR art. 28 gjelder ifølge fortalen (Tolkning) | EHDS fortale 77 | |

**Motstrid om statistikkforespørsler.** Art. 74 nr. 1 tredje ledd og fortale 79 gjør HDAB til databehandler for databrukeren når HDAB lager svaret på en forespørsel. Fortale 72 sier derimot at HDAB i slike saker «will remain sole controller» for personopplysningene som trengs for svaret, og at databrukeren bare behandler ikke-personlige data. Artikkelteksten er bindende, mens fortalen er tolkningsmoment. Motstriden bør likevel føres som åpent spørsmål. Malen for forespørsler ber søkeren oppgi behandlingsgrunnlag etter GDPR art. 6 nr. 1 for behandlingen som lager svaret, hvis kildedataene inneholder personopplysninger [UTK-MALER-VEDLEGG vedlegg III pkt. 5.2]. Det passer med artikkelteksten [EHDS art. 69 nr. 2 bokstav f].

**Kommisjonens SPE.** Art. 75 nr. 9 gjør kontaktpunktene til felles behandlingsansvarlige for behandling i Kommisjonens SPE. Art. 74 nr. 1 gjør databrukeren til behandlingsansvarlig for sin behandling i SPE-et. Utkastet om HealthData@EU sier at ansvaret til de felles behandlingsansvarlige gjelder uten at art. 73 og 74 berøres [HDEU-KOM art. 22 nr. 1]. Det forklarer ikke hvordan rollene skal fordeles (Åpent). Utkastets regler om felles behandlingsansvar og Kommisjonen som databehandler (art. 17–23) står i `06-grenseoverskridende-tilgang.md`.

**Avtaler og maler.** Kommisjonen kan fastsette en mal for avtaler mellom behandlingsansvarlige og databehandlere etter art. 74 nr. 1 og 2 [EHDS art. 74 nr. 3]. Et slikt initiativ ble ikke funnet blant EHDS-initiativene på Have your say per 23.12.2026 [HYS]. Utkastet til tillatelsesmal angir rollene når det gis pseudonymiserte data. Databrukeren er da behandlingsansvarlig, og HDAB eller den tiltrodde dataholderen er databehandler når data gis gjennom SPE-et. Malen viser også til avtaler om felles behandlingsansvar og databehandleravtaler [UTK-MALER-VEDLEGG vedlegg II pkt. 2.5].

Tolkning for arkitekturarbeid: En modell bør vise HDAB i minst to roller. HDAB er behandlingsansvarlig når den mottar, kobler og klargjør data, og databehandler når databrukeren analyserer i SPE-et. Det betyr at samme system, for eksempel SPE-et, kan inngå i behandlinger med ulike behandlingsansvarlige.

## Norge

- Høringsnotatet bruker ordet «dataansvarlig» om behandlingsansvarlig (controller) [HN pkt. 7.5.1, s. 119]. Begrepene står i `02-begreper-og-roller.md`.
- Planlagte norske løsninger for SPE og koblingsnøkler står i `16-norge-malbilde-losninger-og-ansvar.md`.

## Status for sentrale påstander

| Påstand | Status | Kilde | ID |
|---|---|---|---|
| EHDS gir rettslig grunnlag for sekundærbruk. Dataholder: art. 6 nr. 1 bokstav c. HDAB: bokstav e. Databruker må vise eget grunnlag | Besluttet, anvendes i EU fra 26.3.2029 | EHDS fortale 52; art. 68 nr. 1 bokstav c | {EU-PERS-001} |
| Datatilsynsmyndighetene håndhever reservasjonsretten og kan ilegge gebyr opp til GDPR art. 83 | Besluttet, anvendes i EU fra 26.3.2029 | EHDS art. 65 | {EU-PERS-002} |
| Anonyme data først. Pseudonyme data bare når det er godt nok begrunnet | Besluttet, anvendes i EU fra 26.3.2029 | EHDS art. 66 nr. 2–3 | {EU-PERS-003} |
| Nøkkelen til å reversere pseudonymisering skal bare være hos HDAB eller en betrodd tredjepart etter nasjonal rett | Besluttet, anvendes i EU fra 26.3.2029 | EHDS art. 66 nr. 3 | {EU-PERS-004} |
| Tilgang etter datatillatelse bare i SPE. Bare ikke-personlige data kan lastes ned | Besluttet, anvendes i EU fra 26.3.2029 | EHDS art. 73 nr. 1–2 | {EU-PERS-005} |
| SPE-krav: bare utkast per 23.12.2026, høringen er avsluttet. Mottaksområde og instans per tillatelse | Forslag (rettsakt: Utkast) | UTK-SPE; HYS initiativ 17192 | {EU-PERS-006} |
| Dataholder er behandlingsansvarlig for å gjøre data tilgjengelig. HDAB er behandlingsansvarlig for sine oppgaver | Besluttet, anvendes i EU fra 26.3.2029 | EHDS art. 74 nr. 1 | {EU-PERS-007} |
| HDAB er databehandler for databrukeren ved behandling i SPE og ved svar på forespørsel | Besluttet, anvendes i EU fra 26.3.2029. Motstrid med fortale 72 | EHDS art. 74 nr. 1 tredje ledd | {EU-PERS-008} |
| Tiltrodd dataholder er behandlingsansvarlig for tilgjengeliggjøring og databehandler i SPE | Besluttet, anvendes i EU fra 26.3.2029 | EHDS art. 74 nr. 2 | {EU-PERS-009} |
| Kontaktpunktene er felles behandlingsansvarlige, og Kommisjonen er databehandler, i HealthData@EU og i Kommisjonens SPE | Besluttet, anvendes i EU fra 26.3.2029 | EHDS art. 75 nr. 9–10 | {EU-PERS-010} |
