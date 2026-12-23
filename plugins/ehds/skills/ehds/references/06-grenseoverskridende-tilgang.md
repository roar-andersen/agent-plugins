# Grenseoverskridende tilgang og flerlandssøknad

Fila forklarer hvordan en søker får tilgang til helsedata fra flere land etter EHDS: én søknad med tre innganger, automatisk videresending, beslutning i hvert land, grenseoverskridende registre (art. 76), nasjonalt kontaktpunkt og det juridiske innholdet i utkastet til gjennomføringsforordning om HealthData@EU. Den tekniske løsningen (Release 9) står i `07-healthdata-eu-infrastruktur.md`. Søknadens innhold, frister og maler står i `05-soknad-tillatelse-og-foresporsel.md`.

Søkeord: grenseoverskridende tilgang, flerlandssøknad, cross-border access, single application, multi-country application, automatisk videresending, automatic forwarding, gjensidig anerkjennelse, mutual recognition, nasjonalt kontaktpunkt for sekundærbruk, national contact point for secondary use, NCP, HealthData@EU, sentralplattform, central platform, autorisert deltaker, authorised participant, grenseoverskridende registre, art. 67 nr. 3, art. 68 nr. 5, art. 68 nr. 8, art. 75, art. 76, art. 96, Ares(2026)8339104, connected entity, tilkoblet enhet, samsvarskontroll, compliance check

## Innhold

- Hva som gjelder hvor
- Én søknad, tre innganger
- Hvert land beslutter selv
- Grenseoverskridende registre og nettverk (art. 76)
- Nasjonalt kontaktpunkt og HealthData@EU (art. 75)
- Utkastet til gjennomføringsforordning om HealthData@EU
- Hva Release 9 dokumenterer
- Eksempelsak: en forsker trenger data fra Norge og et annet europeisk land
- Status

## Hva som gjelder hvor

Reglene om flerlandssøknad står i kapittel IV i forordningen. Kapittel IV anvendes i EU fra 26.3.2029. Plikten til å utpeke nasjonalt kontaktpunkt (art. 75 nr. 1) og hjemmelen for gjennomføringsrettsakter om HealthData@EU (art. 75 nr. 12) anvendes allerede fra 26.3.2027 [EHDS art. 105]. I Norge gjelder ingenting av dette før forordningen er innlemmet i EØS-avtalen og gjennomført i norsk rett. Per 23.12.2026 er den ikke innlemmet [EFTA-EEALEX]. Se `13-norge-rettslig-status-og-lovarbeid.md`.

## Én søknad, tre innganger

Når søkeren vil ha data fra dataholdere i mer enn ett medlemsland, eller fra autoriserte deltakere i HealthData@EU, skal søkeren sende **én** søknad [EHDS art. 67 nr. 3] {EU-ACCESS-201}. Søkeren kan velge mellom tre innganger:

| Inngang | Hvem tar imot | Kilde |
|---|---|---|
| 1 | Helsedatatilgangsorganet (health data access body, HDAB) i landet der søkeren har sin hovedetablering | [EHDS art. 67 nr. 3] |
| 2 | HDAB i et land der en av dataholderne er etablert | [EHDS art. 67 nr. 3] |
| 3 | Kommisjonens tjeneste i HealthData@EU | [EHDS art. 67 nr. 3; art. 96 nr. 1 bokstav e] |

Søknaden skal videresendes **automatisk** til de relevante autoriserte deltakerne og til HDAB-ene i landene der de oppgitte dataholderne er etablert [EHDS art. 67 nr. 3] {EU-ACCESS-202}. Forordningen sier ikke hvem som videresender når søknaden kommer inn via inngang 1 eller 2, eller hvordan. For inngang 3 er det Kommisjonens tjeneste som skal videresende til kontaktpunktene [EHDS art. 96 nr. 1 bokstav e].

Søknaden skal beskrive hvilke data som ønskes, og om mulig den geografiske dekningen når data hentes fra flere land [EHDS art. 67 nr. 2 bokstav d]. Øvrig innhold og saksgang: se `05-soknad-tillatelse-og-foresporsel.md`.

## Hvert land beslutter selv

Ved flerlandssøknad har hvert HDAB, og hver relevant autorisert deltaker, fortsatt ansvaret for å innvilge eller avslå tilgang til data innenfor sitt område [EHDS art. 68 nr. 5 første ledd] {EU-ACCESS-203}. Det blir altså ikke ett felles vedtak.

- Organene skal informere hverandre om vedtakene, og de kan ta hensyn til den informasjonen når de selv avgjør saken [EHDS art. 68 nr. 5 andre ledd].
- «A data permit issued by one health data access body may benefit from mutual recognition by the other health data access bodies.» [EHDS art. 68 nr. 5 tredje ledd] Gjensidig anerkjennelse er en mulighet, ikke en plikt (Tolkning av «may»).
- Organene som har gitt tillatelse, kan beslutte å gjøre dataene tilgjengelige i et sikkert behandlingsmiljø (secure processing environment, SPE) som Kommisjonen tilbyr [EHDS art. 68 nr. 8]. Se `09-personvern-ansvar-og-sikre-miljoer.md` om art. 75 nr. 9.

Etiske vurderinger skjer etter nasjonal rett i landene [EHDS art. 67 nr. 2 bokstav j; art. 68 nr. 1 bokstav f]. Frister og gebyrer følger hvert HDAB: se `05-soknad-tillatelse-og-foresporsel.md` og `11-gebyrer-klage-og-handheving.md`.

## Grenseoverskridende registre og nettverk (art. 76)

| Situasjon | Hvilket HDAB avgjør søknaden | Kilde |
|---|---|---|
| Grenseoverskridende register eller database | HDAB der dataholderen for registeret er registrert | [EHDS art. 76 nr. 1] |
| Registeret har felles behandlingsansvarlige | HDAB i landet der en av de felles behandlingsansvarlige er etablert | [EHDS art. 76 nr. 1] |
| Registre i flere land danner ett nettverk på EU-nivå med koordinator | HDAB i landet der nettverkets koordinator er etablert | [EHDS art. 76 nr. 2] |

{EU-ACCESS-204}

## Nasjonalt kontaktpunkt og HealthData@EU (art. 75)

| Regel | Kilde |
|---|---|
| Hvert medlemsland utpeker **ett** nasjonalt kontaktpunkt for sekundærbruk (national contact point for secondary use). Det er en «organisational and technical gateway» for grenseoverskridende tilgjengeliggjøring | [EHDS art. 75 nr. 1] |
| Kontaktpunktet kan være det koordinerende HDAB. Navn og kontaktinformasjon meldes til Kommisjonen innen 26.3.2027 og gjøres offentlig | [EHDS art. 75 nr. 1] {EU-INFRA-201} |
| Unionens tilgangstjeneste (Union health data access service) er kontaktpunkt for EUs institusjoner og organer. Se `04-hdab-dataholdere-og-databrukere.md` | [EHDS art. 75 nr. 2] |
| Kontaktpunktene og Unionens tilgangstjeneste skal koble seg til HealthData@EU og samarbeide tett med hverandre og Kommisjonen | [EHDS art. 75 nr. 3] |
| Forskningsinfrastrukturer basert på EU-rett kan bli autoriserte deltakere. Tredjeland og internasjonale organisasjoner: se `12-internasjonal-tilgang-og-tredjeland.md` | [EHDS art. 75 nr. 4 og 5] |
| Hvert kontaktpunkt og hver autorisert deltaker skaffer selv teknisk evne til å koble seg til og følger de tekniske spesifikasjonene | [EHDS art. 75 nr. 6] |
| Medlemslandene og Kommisjonen etablerer HealthData@EU. Kommisjonen utvikler og drifter sentralplattformen og behandler helsedata bare som databehandler | [EHDS art. 75 nr. 7 og 8] {EU-INFRA-202} |
| HealthData@EU skal søkes gjort interoperabelt med andre felles europeiske dataområder | [EHDS art. 75 nr. 11] |

Kontaktpunktenes rolle som felles behandlingsansvarlige (art. 75 nr. 10) og Kommisjonens SPE (art. 75 nr. 9) står i `09-personvern-ansvar-og-sikre-miljoer.md`. Kommisjonens samlede oppgaver (art. 96) og styringsgruppen for HealthData@EU (art. 95) står i `08-eu-styring-og-rettsakter.md`.

## Utkastet til gjennomføringsforordning om HealthData@EU

Kommisjonen la 1.9.2026 fram et utkast til gjennomføringsforordning om HealthData@EU, Ares(2026)8339104, med hjemmel i art. 63 nr. 7 og art. 75 nr. 12 [UTK-HDEU fortalen, s. 2]. EHDS-komiteen ga positiv uttalelse til den reviderte teksten D120020/02 den 8.12.2026 [KOMITE-STEMME]. Tabellen følger denne versjonen. Per 23.12.2026 er det fortsatt et utkast [HYS initiativ 16155]. Se også `08-eu-styring-og-rettsakter.md` {EU-AKT-205}.

| Tema | Innhold i D120020/02 | Kilde |
|---|---|---|
| Arkitektur | Tre deler: sentralplattformen, de tilkoblede enhetenes egne systemer og sikre forbindelser mellom dem | [HDEU-KOM art. 3 nr. 1] |
| Ansvarsdeling | Kommisjonen har ansvar for sentralplattformen. Hver tilkoblet enhet (connected entity) har ansvar for egne systemer og sin forbindelse | [HDEU-KOM art. 3 nr. 2] |
| Sentralplattformens oppgaver | Utveksling og ruting, innsending og automatisk videresending av søknader etter art. 67 nr. 3, utveksling av blant annet anmodninger om tilleggsopplysninger, katalogsammenkobling, EU-datasettkatalogen og verktøy for håndhevingsinformasjon | [HDEU-KOM art. 4 nr. 1] |
| Ingen saksbehandling sentralt | Funksjonene for innsending og utveksling omfatter verken realitetsvurdering av søknader eller vedtak | [HDEU-KOM art. 4 nr. 2] {EU-INFRA-203} |
| Teknisk dokumentasjon | Grensesnitt, meldingsformater og protokoller fastsettes i teknisk dokumentasjon som Kommisjonen lager og styringsgruppen godkjenner | [HDEU-KOM art. 5 nr. 3; art. 6 nr. 3] |
| Endringer | Hovedutgivelser (major release) som krever tilpasning hos de tilkoblede, godkjennes av styringsgruppen. Mindre utgivelser håndteres av Kommisjonen | [HDEU-KOM art. 2 bokstav d og e; art. 7] |
| Samsvarskontroll | Kriterier, dokumentasjonskrav og versjon skal være tilgjengelige i god tid. Kommisjonen kontrollerer før tilkobling og deretter minst hvert femte år. En meldt vesentlig endring som sannsynligvis påvirker etterlevelsen, kan utløse en tilleggskontroll | [HDEU-KOM art. 10 nr. 7 og art. 11 nr. 1–3] |
| Tilkobling av kontaktpunkt | Kontaktpunktet melder fra når det er klart. Ved positivt utfall kobles det til uten ny tillatelse. Ved brudd kan det kobles fra midlertidig, men ikke utelukkes for godt | [HDEU-KOM fortale 8 og art. 13–14] |
| Midlertidig frakobling | Kommisjonen og enheten skal koordinere tiltak for å begrense avbrudd i pågående saker og behandling så langt sikker drift tillater det. Enheten skal informere berørte uten ugrunnet opphold | [HDEU-KOM art. 12 nr. 9] |
| Autoriserte deltakere | Styringsgruppen godkjenner tilkobling for deltakere etter art. 75 nr. 4. For tredjeland og internasjonale organisasjoner etter nr. 5 bekrefter den at de er klare. Tilkobling krever også at rettsakten etter art. 75 nr. 13 er vedtatt og i kraft | [HDEU-KOM art. 15 nr. 5–6] |
| Personopplysninger i sentralplattformen | Begrenset til søknadsopplysninger etter art. 67 nr. 2 bokstav a og 69 nr. 2 bokstav a, håndhevingsverktøyet og brukerdata | [HDEU-KOM art. 17] |
| Anvendelse | Fra 26.3.2029 | [HDEU-KOM art. 26] |

Utkastet nevner ikke eDelivery, AS4, Domibus eller dispatcher (søk i hele teksten). Teknologivalgene i Release 9 er derfor ikke rettslige krav i utkastet (Tolkning). Behandlingsansvar og Kommisjonens SPE (art. 18–23 i utkastet): se `09-personvern-ansvar-og-sikre-miljoer.md`. Verktøyet for håndhevingsinformasjon (art. 24–25): se `11-gebyrer-klage-og-handheving.md`.

**Rettelse siden høringen.** Henvisningene i art. 6 nr. 3 bokstav c og d går nå til art. 10 og 8. Art. 14 nr. 2 viser til art. 11 nr. 6. Avvikene i høringsutkastet er dermed rettet i komitéteksten [UTK-HDEU art. 6 nr. 3 og art. 14 nr. 2] [HDEU-KOM art. 6 nr. 3 og art. 14 nr. 2].

## Hva Release 9 dokumenterer

Release 9 dokumenterer bare inngang 3: søknaden opprettes i sentralplattformen og sendes til kontaktpunktene i landene søknaden gjelder [R9-151 kap. 3.4, s. 36] {EU-INFRA-207}. Kontaktpunktet skal kunne *motta* søknader, sende status, vedtak og tillatelser, men det finnes ikke noe krav om at kontaktpunktet skal kunne sende inn en søknad det har fått nasjonalt [R9-151 kap. 2, s. 22]. Hvordan inngang 1 og 2 skal virke teknisk, er ikke funnet i Release 9. Utkastet pålegger sentralplattformen å muliggjøre automatisk videresending etter art. 67 nr. 3 [HDEU-KOM art. 4 nr. 1 bokstav b], men sier ikke hvordan en søknad levert nasjonalt kommer inn (Tolkning).

Kommisjonens dokumentasjonsside beskriver samme vei: søkeren bruker et felles skjema i sentralplattformen, infrastrukturen sender søknaden til kontaktpunktene, og de fordeler den til de kompetente HDAB-ene [HDEU-DOK «HealthData@EU Central Platform»]. TEHDAS2s utkast til teknisk spesifikasjon for saksbehandlingssystem hos HDAB (versjon 0.5) beskriver også bare søknader som kommer fra sentralplattformen gjennom kontaktpunktet [TEHDAS2-D6.4 krav R7.3.6, s. 19; kap. 14, s. 33]. Mer om Release 9: se `07-healthdata-eu-infrastruktur.md`.

## Eksempelsak: en forsker trenger data fra Norge og et annet europeisk land

### Når EHDS gjelder

Forutsetning: kapittel IV anvendes (i EU fra 26.3.2029), og for Norges del er forordningen innlemmet i EØS-avtalen og gjennomført i norsk rett. Gangen blir slik:

1. Forskeren finner datasettene i EU-datasettkatalogen, som kobler sammen de nasjonale katalogene [EHDS art. 79]. Se `10-metadata-kataloger-og-kvalitet.md`.
2. Forskeren sender én søknad gjennom én av de tre inngangene: HDAB i landet der forskeren har hovedetablering, HDAB i Norge eller i det andre landet (der dataholderne er), eller Kommisjonens tjeneste i HealthData@EU [EHDS art. 67 nr. 3].
3. Søknaden videresendes automatisk til HDAB i Norge og HDAB i det andre landet [EHDS art. 67 nr. 3].
4. Hvert HDAB vurderer søknaden etter kriteriene i art. 68 nr. 1 og fatter sitt eget vedtak for data i sitt land [EHDS art. 68 nr. 5]. Det norske organet kan avslå selv om det andre landet innvilger. Organene informerer hverandre og kan legge vekt på hverandres vedtak.
5. Etisk vurdering skjer etter nasjonal rett i hvert land [EHDS art. 67 nr. 2 bokstav j]. Reservasjon følger ordningen i hvert land: se `17-innbyggerrettigheter-og-tjenester.md`.
6. Hvert HDAB gjør sine data tilgjengelige i et SPE, eller organene kan beslutte å bruke Kommisjonens SPE for data fra flere land [EHDS art. 68 nr. 8]. Forordningen beskriver ikke hvordan data fra to land kobles sammen i praksis (Tolkning).

FHI er utpekt som koordinerende tilgangsorgan. Departementet har foreslått FHI som nasjonalt kontaktpunkt. Antallet tilgangsorganer er åpent {NO-ORG-001} {NO-ORG-002}. Se `13-norge-rettslig-status-og-lovarbeid.md` og `16-norge-malbilde-losninger-og-ansvar.md`.

### Per 22.12.2026

- I EU anvendes ikke kapittel IV før 26.3.2029 [EHDS art. 105]. Det finnes derfor ingen flerlandssøknad etter EHDS ennå. Forskeren må søke i hvert land etter nasjonale regler (Tolkning).
- Forordningen er ikke innlemmet i EØS-avtalen [EFTA-EEALEX], og den norske loven er bare foreslått. Se `13-norge-rettslig-status-og-lovarbeid.md`.
- Norske data søkes etter dagens nasjonale ordning. Hva det betyr for søkere fra andre land, rettslig og praktisk: se `14-norge-dagens-ordning.md`.
- Kommisjonen har publisert programvare og dokumentasjon for sentralplattformen (Release 9), men produksjonssetting er ikke bekreftet: se `07-healthdata-eu-infrastruktur.md` {EU-INFRA-204}. Selv om plattformen var i drift, ville en søknad der ikke ha virkning etter EHDS før kapittel IV anvendes (Tolkning).

## Status

| Påstand | Status | Kilde | ID |
|---|---|---|---|
| Flerlandssøknad: én søknad gjennom én av tre innganger | Vedtatt i EU, anvendes fra 26.3.2029. Gjelder ikke i Norge per 23.12.2026 | [EHDS art. 67 nr. 3; art. 105] | EU-ACCESS-201 |
| Søknaden videresendes automatisk til HDAB-ene der dataholderne er etablert | Vedtatt i EU, anvendes fra 26.3.2029 | [EHDS art. 67 nr. 3] | EU-ACCESS-202 |
| Hvert HDAB beslutter for sitt område. Gjensidig anerkjennelse er mulig | Vedtatt i EU, anvendes fra 26.3.2029 | [EHDS art. 68 nr. 5] | EU-ACCESS-203 |
| Grenseoverskridende registre: HDAB der dataholderen er registrert avgjør | Vedtatt i EU, anvendes fra 26.3.2029 | [EHDS art. 76] | EU-ACCESS-204 |
| Ett nasjonalt kontaktpunkt per land, meldes innen 26.3.2027 | Vedtatt i EU, anvendes fra 26.3.2027 | [EHDS art. 75 nr. 1; art. 105] | EU-INFRA-201 |
| Kommisjonen drifter sentralplattformen og er databehandler | Vedtatt i EU | [EHDS art. 75 nr. 8] | EU-INFRA-202 |
| Sentralplattformen skal ikke vurdere søknader eller fatte vedtak | Forslag (utkast, ikke vedtatt per 23.12.2026) | [HDEU-KOM art. 4 nr. 2] | EU-INFRA-203 |
| Release 9 dokumenterer bare søknad opprettet i sentralplattformen | Kilde, per 21.12.2026 | [R9-151 kap. 3.4, s. 36; kap. 2, s. 22] | EU-INFRA-207 |
