# Endringslogg for EHDS-pluginen

## 0.2.0 (2026-12-21)

Kunnskapsgrunnlaget er lagt inn. Kunnskapsdato 21.12.2026.

- 21 referanser om EU-regelverket for sekundærbruk, den norske gjennomføringen, åpne spørsmål, diagrammer og formidling, og om oppdatering.
- Kilderegister (`knowledge-basis.json`) med adresse, dokumentdato, kontrolldato og SHA-256 for hver kilde.
- Påstandsregister (`paastander.json`) med stabile ID-er. Hver påstand har beslutningsstatus, implementasjonsstatus, rettsaktstatus, belegg og virkeområde.
- LikeC4-modell med bare offentlig innhold og sju visninger. `diagram.py` tegner Mermaid (standard), C4-PlantUML og forklaringstabeller.
- Kildevakt (`kildevakt.json`, `kildevakt.py`) med modusene `status`, `sjekk` og `oppdater`, maskinelle sjekker mot Cellar, «Have your say» og Stortinget, kalender, ledetråder og søketemaer.
- `valider.py` kontrollerer kildemerker, påstander, modell, delingsregler og indeks.
- Kjernefortelling og presentasjonsdreiebok.
- 15 evalueringstilfeller for `claude plugin eval`.

## 0.1.0

Tomt skall i marketplace.
