# FEST 2.5.1-ekspert: brukerveiledning

Pluginen hjelper deg med FEST 2.5.1, DMPs legemiddeldata for eResept. Den har tre deler:

| Del | Hva du får | Krever |
|---|---|---|
| Kunnskap | Informasjonsmodell, XML/XSD, mapping og forretningsregler, med kildehenvisninger | Ingenting |
| Lokale FEST-filer | Søk og oppslag i faktiske legemidler, pakninger, refusjoner og interaksjoner | Lastes ned automatisk første gang du spør om konkrete data, se under |
| Webservice | Veiledning og testede C#/.NET-klienter for `FestService251.svc` (`GetM30`) | Ingenting |

## Kom i gang

1. **Installer pluginen** (én gang):
   - Claude Code: `claude plugin marketplace add roar-andersen/agent-plugins`, deretter `claude plugin install fest-251-ekspert@roar-agent-plugins`
   - Codex: `codex plugin marketplace add roar-andersen/agent-plugins`
   - Har du den eldre `gpt-ce3361437e4b78daf6a2d783c10fce51`: avinstaller den først. Den oppdateres ikke til det nye navnet.
2. **Sjekk Python**: Kjør `python --version` (eller `py --version` på Windows). Du trenger 3.10 eller nyere. Mangler Python, installer det fra python.org.
3. **FEST-filene lastes ned automatisk**: Første gang du spør om konkrete data (for eksempel «Hva er ID_…?» eller «Finn pakninger med paracetamol»), laster pluginen ned Rekvirent, Institusjon og Veterinær fra DMP uten å spørre først. Mappen er `Dokumenter/FEST`, eller `FEST` i hjemmemappen hvis `Dokumenter` mangler. Nedlastingen er ca. 31 MB, filene tar ca. 830 MB på disk med søkeindeks, og det tok rundt ett minutt i test. Vil du heller ha det nå, skriv «Kom i gang med FEST-pluginen». Vil du ha en annen mappe eller færre uttrekk, si det i samme melding. Vil du ikke ha automatisk nedlasting, si «ikke last ned» først, eller registrer egne filer først («registrer denne FEST-filen …»); da er oppsettet allerede gjort. Spørsmål om modellen og webservicen utløser ingen nedlasting.
4. **Prøv et søk**: For eksempel «Finn pakninger med paracetamol i Institusjon-uttrekket».

Agenten forteller hva den laster ned og hvor filene ligger. Vil du fjerne dem igjen, slett mappen og innstillingsfilen (`settings.json` i `%LOCALAPPDATA%/Fest251Expert/` på Windows, ellers `~/.config/Fest251Expert/`).

## Hvilke uttrekk skal jeg velge?

| Uttrekk | Bruk når du jobber med | Nedlasting | Diskplass med indeks |
|---|---|---:|---:|
| Rekvirent | Forskrivning utenfor institusjon (journalsystem, eResept) | ca. 15 MB | ca. 400 MB |
| Institusjon | Sykehus og sykehjem, inkludert legemiddeldoser og bulk | ca. 15 MB | ca. 400 MB |
| Veterinær | Veterinær forskrivning | ca. 1 MB | ca. 30 MB |

Automatisk nedlasting henter alle tre. Trenger du færre, si det først, for eksempel «last ned bare Institusjon». Bandasjist, NAV og Farmalogg lastes ikke ned automatisk. Har du slike filer, be agenten registrere dem («registrer denne FEST-filen …»).

## Holde filene oppdatert

DMP publiserer ny FEST hver 14. dag. Skriv «oppdater FEST-filene». Gamle versjoner beholdes, så et søk kan alltid knyttes til datagrunnlaget det ble gjort i (`HentetDato`). Ingen bakgrunnsjobb installeres.

Dette gjelder bare de lokale dataene. Pluginens egen kunnskap (referansene, kildehenvisningene og C#-eksemplene) er et øyeblikksbilde som oppdateres på en annen måte, se [Oppdatere kunnskapsgrunnlaget](#oppdatere-kunnskapsgrunnlaget-for-vedlikeholdere).

## Hvor gammelt er kunnskapsgrunnlaget?

Første gang pluginen svarer på grunnlag av kunnskapsfilene i en samtale, oppgir den når kunnskapsgrunnlaget sist ble gjennomgått og hvilke kildeversjoner det bygger på. Er grunnlaget eldre enn 180 dager, sier den fra om at det kan være utdatert. Datoene står i `skills/instructions/lookup/knowledge-basis.json`. De er ikke det samme som `HentetDato` i FEST-filene dine. Spør «hvor gammelt er kunnskapsgrunnlaget?» for å få dem per kilde. `null` betyr at opplysningen ikke er registrert.

## Eksempler på spørsmål

- «Hvordan henger legemiddelpakning, refusjon og byttegruppe sammen?»
- «Hva er forskjellen på fullt og inkrementelt uttrekk?»
- «Finn pakningen med varenummer 123456 i Rekvirent.»
- «Hvilke endepunkter har FestService251 i test og produksjon?»
- «Vis en C#-klient som henter inkrementelle oppdateringer med GetM30.»
- «Hvorfor får jeg Returkode 5 fra FEST?»

## Webservice-integrasjon i C#/.NET

Referansen `skills/instructions/references/10-webservice-integrasjon-dotnet.md` beskriver kontrakten, oppdateringsløkken, returkoder, meldingsstørrelser og feilbehandling. Den skiller mellom DMP-krav, WSDL-kontrakt, testet oppførsel og implementasjonsråd. Kjørbare eksempler for .NET 10 ligger i `skills/instructions/examples/dotnet/`:

```text
dotnet run --project skills/instructions/examples/dotnet/HttpClient -- full Veterinær
dotnet run --project skills/instructions/examples/dotnet/HttpClient -- update Rekvirent
```

Eksemplene kaller testmiljøet på internett som standard. Sett miljøvariabelen `FEST_ENDPOINT` for et annet endepunkt.

## Oppdatere kunnskapsgrunnlaget (for vedlikeholdere)

Kunnskapsgrunnlaget er referansene `00`–`08` og `10` i `skills/instructions/references/`, eksemplene i `skills/instructions/examples/dotnet/` og kildeopplysningene i `skills/instructions/lookup/knowledge-basis.json`. Det oppdateres av en vedlikeholder i dette repoet, ikke av brukerne, og leveres som ny pluginversjon. Den fullstendige rutinen står i `skills/instructions/references/11-oppdatering-av-kunnskapsgrunnlaget.md`. Du kan også be agenten: «Oppdater kunnskapsgrunnlaget». Den følger samme rutine og stopper for bekreftelse før den omskriver referanser.

**Når:** DMP har gitt ut ny implementeringsveiledning, grensesnittdokumentasjon, meldingsbeskrivelse, XSD eller WSDL. Tjenesten oppfører seg annerledes enn testprotokollen. En nedlastingsadresse virker ikke lenger. Det er funnet en feil. Eller `knowledgeDate` er eldre enn `staleAfterDays` (180 dager).

**Slik gjør du det:**

1. Opprett en gren fra `main`: `git switch -c kunnskap-<ÅÅÅÅ-MM-DD>`. Kjør `python scripts/plugin_versions.py` og `python -m unittest discover -s tests -v` først, så du vet at utgangspunktet er grønt. Arbeid i repoet, ikke i en installert kopi.
2. Last ned kildene til en tom midlertidig mappe **utenfor** repoet, og beregn `sha256sum`. Kildene og adressene står i `knowledge-basis.json`; start på DMPs nedlastingsside for FEST. Ikke legg PDF-er, XSD-er, WSDL-kopier, FEST XML/ZIP, indekser eller innstillinger i repoet.
3. Sammenlign med `knowledge-basis.json`. Lik hash betyr uendret kilde. Avvikende hash betyr at referansene i `usedIn` må gås gjennom. Står hashen som `null`, kontroller kildehenvisningene (side, kapittel, XSD-plassering) mot dokumentet før du registrerer den.
4. Oppdater referansene. Behold formatet og skill `DIREKTE_KILDE`, `AVLEDET_XSD`, `AVLEDET_WSDL`, `TESTET` og `TOLKNING`. En kardinalitet er aldri `TOLKNING`. Det som ikke kan belegges i kildene, merkes `UAVKLART`. Nye kilde-ID-er føres inn i kilderegisteret i `00-kildebruk-og-svarregler.md` og i `knowledge-basis.json`.
5. Test tjenesten og adressene på nytt. Kjør punktene i testprotokollen i `10-webservice-integrasjon-dotnet.md` du kan nå, og kontroller at hver nedlastingsadresse svarer. Oppdater testdatoen bare for det du faktisk har testet. NHN-endepunktene krever Helsenett og beholder «ikke testet».
6. Oppdater `knowledge-basis.json` (dokumentdato, adresse, `sha256`, `checkedAt` per kilde). Sett `knowledgeDate` til dagens dato bare etter full gjennomgang av alle kildene. Ved delvis gjennomgang står `knowledgeDate` urørt, og PR-en sier hva som er kontrollert.
7. Øk versjonen: `python scripts/plugin_versions.py --plugin fest-251-ekspert --bump patch` for rettelser og ren kontroll, `minor` for nytt innhold, `major` for brytende endringer.
8. Kjør `python scripts/plugin_versions.py` og `python -m unittest discover -s tests -v` på nytt. Bygg .NET-eksemplene hvis de er endret.
9. Lever PR til `main`, og ikke merge den selv. Beskriv kildene (ID, dokumentdato, gammel og ny hash), endrede referanser, hva som er testet på nytt, hva som ikke er kontrollert, og om `knowledgeDate` er flyttet.

En ny FEST-versjon (utover 2.5.1) er ikke en rutineoppdatering. Navnet `fest-251-ekspert` er pluginens identitet, så en egen plugin eller et navnebytte krever en eksplisitt beslutning og en migreringsmerknad her i README.

## Begrensninger

- Filstøtten krever en agentvert som kan kjøre Python lokalt (Codex eller Claude Code). I nettleser og mobil virker bare kunnskaps- og webservicedelen.
- Lokale filer kontrolleres, men XSD-valideres ikke.
- Pluginen kaller ikke webservicen selv. Den hjelper deg med å lage klienten.
- Gjelder bare FEST 2.5.1.
- Kunnskapsgrunnlaget er et øyeblikksbilde av DMPs dokumenter og av tjenestens oppførsel ved siste gjennomgang. Pluginen sjekker ikke selv om DMP har publisert noe nytt.

Feil i FEST-data meldes til DMP på `fest@dmp.no`. Feil i pluginen meldes som issue i GitHub-repoet.
