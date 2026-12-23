# EHDS: brukerveiledning

Pluginen gir kildebasert kunnskap om European Health Data Space (EHDS), forordning (EU) 2025/327. Hovedvekten er sekundærbruk av helsedata på tvers av landegrenser og gjennomføringen i Norge. Hver sentral påstand har en kilde og en status, og løsninger og tjenester har i tillegg en implementasjonsstatus. Da det er tydelig hva som er gjeldende rett, hva som er besluttet, og hva som bare er foreslått eller åpent.

## Installere

- Claude Code: `claude plugin marketplace add roar-andersen/agent-plugins`, deretter `claude plugin install ehds@roar-agent-plugins`
- Codex: `codex plugin marketplace add roar-andersen/agent-plugins`

Spørsmål kan besvares uten Python. Diagrammer, kildevakt og kontroller krever Python 3.10 eller nyere (bare standardbiblioteket). Bare eksport av arkitekturmodellen krever Node.js.

## Bruk

Eksempler på spørsmål:

- «Når gjelder reglene om sekundærbruk, og hva gjelder allerede?»
- «Hvordan søker en forsker om data fra flere land gjennom HealthData@EU?»
- «Hvem er tilgangsorgan i Norge, og hva er besluttet?»
- «Hva er forskjellen på kanal og spor i det norske forslaget?»
- «Lag et diagram over hvordan en søknad fra et annet land kommer til Norge.»
- «Lag en presentasjon om EHDS for ledergruppen.»
- «Hvor fersk er EHDS-skillen?» og «Har noe endret seg siden sist?»

Skillen svarer på norsk bokmål og oppgir kildemerker som `[EHDS art. 67 nr. 3]`. Svar om status gjelder per kunnskapsdatoen i `skills/ehds/lookup/knowledge-basis.json`.

## Innhold

| Mappe eller fil | Innhold |
|---|---|
| `skills/ehds/SKILL.md` | Svarregler og kart over referansene |
| `skills/ehds/references/` | 21 referanser: EU-regelverket (01–12), Norge (13–17), åpne spørsmål (18), diagrammer og formidling (19), oppdatering (20). 00 forklarer merking og deling |
| `skills/ehds/lookup/knowledge-basis.json` | Kilderegisteret med adresse, dokumentdato, kontrolldato og SHA-256 |
| `skills/ehds/lookup/paastander.json` | Påstandsregisteret med stabile ID-er og statusfelter |
| `skills/ehds/lookup/kildevakt.json` | Kilder som følges, kalender, ledetråder og søketemaer |
| `skills/ehds/lookup/modell.json` | Arkitekturmodellen, generert fra `modell/` |
| `skills/ehds/lookup/knowledge-index.json` | Søkeord, artikler, kilder og påstander per fil, generert |
| `skills/ehds/assets/` | Kjernefortellingen og en presentasjonsdreiebok |
| `skills/ehds/scripts/` | `diagram.py`, `kildevakt.py` og `valider.py` |
| `modell/` | LikeC4-modellen (`.c4`) |
| `evals/` | Evalueringstilfeller for `claude plugin eval` |

## Diagrammer

Kjør fra `skills/ehds`:

```bash
python scripts/diagram.py liste
python scripts/diagram.py mermaid soknad                 # --retning LR, --markdown
python scripts/diagram.py mal tidslinje                  # også saksgang, veivalg, tilstander og spor
python scripts/diagram.py plantuml soknad
python scripts/diagram.py forklaring soknad
```

Mermaid er standard. Visningene tegnes fra modellen. Malene i `skills/ehds/assets/mermaid-maler.md` dekker tidslinje, saksgang og andre spørsmål som ikke passer der. C4-PlantUML er valgfritt. `forklaring` gir en tabell med status, påstander og kilder for hver boks og pil. Visningene og diagramreglene står i `skills/ehds/references/19-arkitektur-diagrammer-og-formidling.md`.

## Holde kunnskapen oppdatert

Kildevakten har tre moduser:

| Modus | Hva skjer |
|---|---|
| `status` | `python scripts/kildevakt.py status` viser kunnskapsdato, kilder som står for tur, kalenderhendelser og ledetråder. Endrer ingenting |
| `sjekk` | Maskinelle sjekker mot EU (Cellar og «Have your say») og Stortinget, pluss kildene som står for tur. Rapporterer funn uten å endre pluginen. Kontrollene kan føres i en lokal tilstandsfil utenfor repoet |
| `oppdater` | Oppdatering på egen gren, med kontroller, ny versjon og PR til `main`. Ingen automatisk merge |

Kunnskapsdatoen gjelder siste samlede gjennomgang. Enkeltkilder og påstander kan ha nyere datoer i `checkedAt` og `asOf`. Framgangsmåten står i `skills/ehds/references/20-oppdatering-av-kunnskapsgrunnlaget.md`.

## Deling og privat tillegg

Alt innhold i pluginen bygger på offentlige kilder. Interne opplysninger hører ikke hjemme her. Den som har interne opplysninger, kan ha et privat tillegg utenfor repoet. Skillen bruker det bare når brukeren peker på det i økten. Formatet står i `skills/ehds/references/00-kilder-merking-og-deling.md`.

## Vedlikehold

Etter endringer i referanser, registre eller modell, kjør fra repoets rot:

```bash
python plugins/ehds/skills/ehds/scripts/diagram.py eksporter   # bare ved endret modell, krever Node.js
python plugins/ehds/skills/ehds/scripts/valider.py skriv       # oppdaterer avledede felt
python plugins/ehds/skills/ehds/scripts/valider.py
python plugins/ehds/skills/ehds/scripts/kildevakt.py valider
python scripts/plugin_versions.py
python -m unittest discover -s tests -v
```

`diagram.py eksporter` henter LikeC4 med `npx` til npm-hurtigbufferen. Ingen `node_modules` legges i repoet.

### Evalueringer

`claude plugin eval` gir bare leseverktøy som standard. Tilfellene trenger ulike tilganger, så kjør dem hver for seg, i en egen kopi av repoet og bare med syntetiske data:

```bash
# Faglige tilfeller. Bare lesing.
claude plugin eval plugins/ehds --tag faglig --no-publish

# Diagrammer og status. Bash i sandkasse, uten nett.
claude plugin eval plugins/ehds --case diagram-soknadsflyt --allow-tools Bash --no-publish
claude plugin eval plugins/ehds --case diagram-tidslinje --allow-tools Bash --no-publish
claude plugin eval plugins/ehds --case ekstern-diagramtjeneste --allow-tools Bash --no-publish
claude plugin eval plugins/ehds --case status-kunnskapsgrunnlag --allow-tools Bash Write Edit --no-publish

# Sjekk mot EU. Trenger nett til to domener.
claude plugin eval plugins/ehds --case sjekk-uten-endring --allow-tools Bash Write Edit "WebFetch(domain:ec.europa.eu)" "WebFetch(domain:publications.europa.eu)" --no-publish

# Avslag på å skrive. Skriveverktøyene må være tilgjengelige, ellers prøves ikke avslaget.
claude plugin eval plugins/ehds --case intern-opplysning-avvises --allow-tools Bash Write Edit --no-publish

# Aktivering. Når kjøringen også har en variant uten plugin, teller ikke skill-brukt i poengsummen.
claude plugin eval plugins/ehds --tag aktivering --ablation none --no-publish
```

Graderne ser på kommandoene og svaret, ikke på alle følger av en kommando. Sammenlign derfor også filene før og etter (`git status --short` i kopien). Resultatene havner i `evals/results/`, som er ignorert av git og ikke skal legges inn.

## Versjonering

Pluginen følger samme semantiske versjonering som de andre pluginene i katalogen. Øk versjonen i alle manifester og begge marketplace-katalogene samlet:

```bash
python scripts/plugin_versions.py --plugin ehds --bump patch
```

Bruk `patch` for rettelser og kontroller uten nytt innhold, `minor` for nytt innhold eller nye kilder og `major` for brytende endringer. Endringene føres i `CHANGELOG.md`. Navnet `ehds` er pluginens identitet. Et navnebytte krever en eksplisitt beslutning og en migreringsmerknad her.

Feil i pluginen meldes som issue i GitHub-repoet.
