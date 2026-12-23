# Norge: målbilde, løsninger og ansvar

Fila beskriver løsningene Norge planlegger for sekundærbruk etter EHDS, hvem som har ansvaret, og hvor langt hver løsning er kommet per 21.12.2026. Hver løsning har både beslutningsstatus og implementasjonsstatus (se `00-kilder-merking-og-deling.md`). Organiseringen av tilgangsorganene står i `13-norge-rettslig-status-og-lovarbeid.md`, innbyggertjenestene i `17-innbyggerrettigheter-og-tjenester.md` og HealthData@EU-infrastrukturen i `07-healthdata-eu-infrastruktur.md`.

Søkeord: målbilde, målarkitektur, helsedata.no, Nye Søksak, saksbehandlingssystem, Munin, metadatakatalog, HealthDCAT-AP, nasjonalt kontaktpunkt, national contact point, NCP, sentral tjeneste for koblingsnøkler, koblingsnøkkeltjeneste, løpenummer, pseudonymisering, sikkert behandlingsmiljø, secure processing environment, SPE, NORTRE, TSD, HUNT Cloud, SAFE, utleveringssentral, veikart, trinnvis innføring, minimumsløsning

## Innhold

- Grunnlaget
- Løsningene
- Merknader per løsning
- Flyten for en søknad fra et annet land
- Faser i veikartet
- Kostnadsanslag

## Grunnlaget

Målbildet bygger mest på FHIs notat og presentasjon til Porteføljerådet 8.10.2026 og på høringsnotatet. Notatet og presentasjonen beskriver planer og anbefalinger. De er ikke vedtak.

FHI anbefaler en minimumsløsning som gjenbruker eksisterende organisatoriske og tekniske løsninger, med trinnvis innføring fra 2029 [SR-2026-12-10 sak 38/26, s. 30]. Strategirådet sluttet seg 10.12.2026 til den overordnede retningen og forutsetningene [SR-2026-12-10-PRES lysbilde 75]. Ifølge FHI gjenstår en anbefaling om endelig løsningsarkitektur [PR-2026-10-08-PRES lysbilde 28].

Fasene i FHIs oversikt fra oktober 2026 er gjengitt i tabellen [PR-2026-10-08-PRES lysbilde 28]. Implementasjonsstatus er avledet av fasen og de andre kildene (Tolkning).

## Løsningene

| Løsning | Hva den gjør | Ansvar | Beslutningsstatus | Implementasjonsstatus | Fase okt. 2026 | ID |
|---|---|---|---|---|---|---|
| helsedata.no | Søknadsportal, veiledning, felles søknadsskjema, kilde- og variabelutforsker | FHI | Gjeldende som portal for dagens ordning. Videreutvikling som nasjonal portal også for EHDS: Forslag | I bruk. EHDS-funksjonene må etableres | – | {NO-DAG-007}; {NO-LOS-001} |
| Nye Søksak | Saksbehandlings- og samhandlingssystem. Leveranse 1 erstatter dagens system, leveranse 2 dekker EHDS-kravene | FHI | Besluttet av FHI at systemet skal utvikles | Må etableres (Tolkning av fasen). Påbegynt utvikling er ikke dokumentert | Planlegging | {NO-LOS-002} |
| Munin | Forvaltningssystem for den nasjonale metadatakatalogen (HealthDCAT-AP) | FHI | Gjeldende. Kobling til EUs metadatainfrastruktur: Plan | I bruk (første versjon). EU-koblingen er under utvikling | Gjennomføring | {NO-LOS-003}; {NO-LOS-008} |
| Nasjonalt kontaktpunkt | Teknisk bro til HealthData@EU: metadata ut, søknader inn, sikker transport | Koordinerende organ etter forslag fra departementet | Forslag | Må etableres | Planlegging | {NO-LOS-004} |
| Sentral tjeneste for koblingsnøkler | Lager løpenumre, filtrerer bort reservasjoner og registrerer brukte løpenumre | Ikke fastsatt. FHI anbefaler tjenesten og regner med egne kostnader til investering og drift | Forslag («anbefalt, ikke besluttet») | Må etableres | Planlegging | {NO-LOS-005} |
| Reservasjonsløsning | Innbyggeren reserverer seg mot tilgjengeliggjøring etter EHDS | Åpent. Se 17 | Åpent | Må etableres | Konsept | {NO-INNB-001} |
| Sikre behandlingsmiljøer (SPE) | Lukket analysemiljø. Forordningen tillater bare nedlasting av ikke-personlige data, blant annet anonymisert statistikk [EHDS art. 73 nr. 2]. FHI beskriver det snevrere: bare godkjente aggregerte resultater [PR-2026-10-08-PRES lysbilde 28] | Ikke dokumentert i offentlige kilder | Forslag. NORTRE er en forutsetning i FHIs planlegging | Under utvikling (tilpasning til EHDS) | EHDS-tilpasninger | {NO-LOS-006} |
| Utlevering til SPE | Felles utleveringssentral eller direkte levering fra dataholder eller tilgangsorgan | Åpent | Åpent | Uavklart | Idé | {NO-LOS-007} |

## Merknader per løsning

**helsedata.no.** Departementet skriver at helsedata.no skal videreutvikles og driftes som nasjonal portal for fellesløsninger med felles søknadsskjema og nasjonal metadatakatalog [HN pkt. 2.3.2.3, s. 17; HN pkt. 11.3.2, s. 164]. EØS-notatet om metadata 11.12.2026 beskriver samme plan og anslår drøyt 22 mill. kr for videreutviklingen med nasjonal katalog. Kostnadene for helsedatainnehaverne er ennå ikke anslått der [EOS-2098 «Økonomiske og administrative konsekvenser for Norge»]. Nettstedet fikk ny teknisk løsning 16.11.2026, og FHI har overtatt drift og vedlikehold fra en ekstern leverandør [HD-OMLEGGING «Endringer på helsedata.no etter teknisk omlegging»]. Dagens funksjoner står i `14-norge-dagens-ordning.md`.

**Nye Søksak.** «FHI har besluttet å utvikle et nytt samhandlings- og saksbehandlingssystem – Nye Søksak» [PR-2026-10-08 sak 37/26, s. 11]. Tre forhold er ikke avklart:

- om andre tilgangsorganer og dataholdere skal bruke hele systemet, deler av det eller egne systemer med integrasjon
- hvordan det koordinerende organet skal ha autoritative søknadsdata for alle søknader i Norge, som notatet sier er nødvendig for koordinering, rapportering til EU og innbyggernes innsyn [PR-2026-10-08 sak 37/26, s. 11]
- om systemet skal registrere hvilket spor hver sak følger. Det avhenger av spørsmålet om kanal og spor i `15-norge-spor-kanaler-og-likebehandling.md` (Tolkning)

**Munin.** FHI planla å sette første versjon i produksjon høsten 2026. Alle dataholdere som omfattes av EHDS, skal levere metadata etter HealthDCAT-AP [PR-2026-10-08 sak 37/26, s. 10]. Fra 16.11.2026 bygger utforskerne på helsedata.no på metadata fra Munin, som erstatter HealthTerm [HD-OMLEGGING «Ny løsning for å utforske datakilder og variabler»]. EU-kravene til metadata står i `10-metadata-kataloger-og-kvalitet.md`.

**Nasjonalt kontaktpunkt.** Notatet beskriver at det koordinerende organet skal etablere og drifte kontaktpunktet, og merker dette «(forslag fra HOD)». Kontaktpunktet er en EU-applikasjon som skal installeres og driftes på FHIs plattform [PR-2026-10-08 sak 37/26, s. 10]. Programvaren utvikles av Kommisjonen, men må installeres, testes, forvaltes og integreres nasjonalt [HN pkt. 11.3.2, s. 164]. Utpekingen av FHI er et forslag (se 13). {NO-ORG-002}

**Sentral tjeneste for koblingsnøkler.** FHI anbefaler tjenesten [PR-2026-10-08 sak 37/26, s. 10]. Den skal

- lage løpenumre for alle populasjoner i en utlevering og samtidig filtrere bort reservasjoner
- få de brukte løpenumrene registrert tilbake
- gi grunnlag for å svare innbyggere om hvilke prosjekter som har brukt dataene deres

Presentasjonen sier: «Sentral koblingsnøkkeltjeneste er anbefalt, ikke besluttet» [PR-2026-10-08-PRES lysbilde 28]. SSB peker på at reservasjoner krever koordinering når koblingsnøkler forvaltes utenfor helsesektoren, og ber om at mer sentralisert nøkkelforvaltning vurderes [HS-SSB s. 2]. FHIs oversikt over nasjonale fellesløsninger regner nasjonal nøkkelforvaltning som en ny løsning [SR-2026-12-10 sak 38/26, s. 31].

**SPE og NORTRE.** NORTRE er et samarbeid mellom HUNT Cloud (NTNU), TSD (UiO) og SAFE (UiB) [NORTRE «Norwegian Trusted Research Environments (NORTRE)»]. Det ble etablert som nasjonal infrastruktur for sensitive data 1.1.2026 [P1S-2026 Del I pkt. 1.5, s. 24]. Kildene sier dette om rollen:

- Departementet mener NORTRE «bør etter departementets vurdering få en sentral rolle» [HN pkt. 2.3.2.3, s. 17].
- Oppgaver knyttet til SPE kan utføres av andre på vegne av tilgangsorganet, for eksempel i NORTRE-samarbeidet, som «kan få en helt sentral rolle» [HN pkt. 7.5.3.5, s. 125].
- Dagens analyseinfrastrukturer oppfyller ikke kravene i forordningen, og tilpasningen pågår [HN pkt. 7.5.3.5, s. 125].
- FHIs notat: «det forutsettes at alle aktører bruker NORTRE-infrastrukturene som SPE fra 2029» [PR-2026-10-08 sak 37/26, s. 10].

I kildene som er kontrollert per 22.12.2026, er det ikke dokumentert at NORTRE skal drifte SPE som tjeneste for tilgangsorganene, eller hvem som har driftsansvaret etter EHDS. Driftsansvaret er Åpent per 22.12.2026. {NO-LOS-006} Kravene til SPE står i `09-personvern-ansvar-og-sikre-miljoer.md`.

**Utlevering til SPE.** FHI vurderer en felles utleveringssentral opp mot direkte levering fra dataholder eller tilgangsorgan. FHI vil drøfte dette med berørte aktører før det kommer en anbefaling [PR-2026-10-08 sak 37/26, s. 11]. {NO-LOS-007}

## Flyten for en søknad fra et annet land

FHIs notat beskriver denne flyten [PR-2026-10-08 sak 37/26, s. 11]:

1. Brukeren fra et EU-land søker via søknadsskjemaet i HealthData@EU.
2. Søknaden går via det nasjonale kontaktpunktet til det koordinerende tilgangsorganet.
3. Det koordinerende organet fordeler søknaden videre til aktuelle tilgangsorganer og dataholdere.

Flyten forutsetter at forordningen gjelder i Norge, og at kontaktpunktet er utpekt. Begge deler er åpne per 23.12.2026 (se 13). Hvordan flerlandssøknader behandles i EU, står i `06-grenseoverskridende-tilgang.md`.

## Faser i veikartet

Helsedirektoratets veikart oppgir tentative tidsplaner [HDIR-VEIKART-FHI; HDIR-VEIKART-EHDS]. Tidsplanene er planer og ikke vedtak.

| Tiltak | Fase | Periode | Eier |
|---|---|---|---|
| Etablering av koordinerende HDAB | Utvikling og begrenset utprøving | 1.1.2025–31.12.2028 | FHI |
| Søknadstjenester, videreutvikling | Utvikling og begrenset utprøving | 1.1.2026–26.3.2029 | FHI |
| Samhandlingstjenester | Konsept, deretter utvikling | 1.1.2026–31.12.2026, deretter 1.1.2027–26.3.2029 | FHI |
| Metadatatjenester, videreutvikling | Utvikling og begrenset utprøving | 1.7.2026–26.3.2029 | FHI |
| Nasjonalt kontaktpunkt | Utvikling og begrenset utprøving | 1.7.2026–26.3.2029 | FHI |
| Sikre analyserom (SPE), videreutvikling | Utvikling og begrenset utprøving | 1.7.2026–26.3.2029 | FHI |
| Reservasjon mot sekundærbruk | Konsept, deretter utvikling | 1.7.2026–30.6.2027 (FHI), deretter 1.7.2027–28.2.2029 (NHN) | FHI og NHN |
| Informasjon om vesentlige funn | Konsept, deretter utvikling | 1.10.2026–24.3.2027 (FHI), deretter 1.4.2027–28.2.2029 (NHN) | FHI og NHN |
| Tilgjengeliggjøre data til sekundærbruk | Tilpasning og innføring | 1.1.2029–26.3.2029 | FHI |
| Andre gruppe datakategorier | Tilpasning og utvidet utprøving | 1.4.2029–30.3.2031 | FHI |

## Kostnadsanslag

Høringsnotatet har foreløpige anslag for investeringskostnader [HN pkt. 11.3.2, s. 164]:

| Løsning | Anslag |
|---|---|
| Saksbehandlingssystem | 17 mill. kr |
| Videreutvikling av helsedata.no med nasjonal metadatakatalog | drøyt 22 mill. kr |
| Kobling av nasjonalt kontaktpunkt til HealthData@EU | nærmere 22 mill. kr |
| Utviklingskostnader for øvrige tilgangsorganer | minst 235 mill. kr |
| NORTRE: heve og samordne sikkerhets- og personverntiltak | 13 mill. kr i økte kostnader |

Budsjettforslaget for 2027 står i `13-norge-rettslig-status-og-lovarbeid.md`.
