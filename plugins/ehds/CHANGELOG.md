# Endringslogg for EHDS-pluginen

## 0.2.0 (2026-12-21)

Kunnskapsgrunnlaget er lagt inn. Kunnskapsdato 21.12.2026. Enkelte kilder er kontrollert på nytt 22.12.2026.

- 21 referanser om EU-regelverket for sekundærbruk, den norske gjennomføringen, åpne spørsmål, diagrammer og formidling, og om oppdatering.
- Kilderegister (`knowledge-basis.json`) med tittel, utgiver og kontrolldato for kildene, og adresse, dokumentdato og SHA-256 der de er kjent. Mangler er forklart i `note`.
- Påstandsregister (`paastander.json`) med stabile ID-er. Hver påstand har belegg, virkeområde og minst én status. Implementasjonsstatus og rettsaktstatus er bare satt der de er relevante.
- LikeC4-modell med bare offentlig innhold og ni visninger. Dagens ordning og målbildet har hver sin status. `diagram.py` tegner Mermaid (standard), C4-PlantUML og forklaringstabeller, alle med kunnskapsdato og EØS-merknad.
- Kildevakt (`kildevakt.json`, `kildevakt.py`) med modusene `status`, `sjekk` og `oppdater`, maskinelle sjekker mot Cellar, «Have your say» og Stortinget, kalender, ledetråder og søketemaer. Funn fra `sjekk` vises til de er innarbeidet, og ufullstendige svar meldes som ikke sjekket.
- `valider.py` kontrollerer kildemerker, påstander, modell, delingsregler og indeks.
- Kjernefortelling og presentasjonsdreiebok.
- Fem Mermaid-maler (tidslinje, saksgang, veivalg, tilstander, spor), statusfarger til egne diagrammer, liggende retning, tegnforklaring og veiledning i valg av diagramtype.
- 18 evalueringstilfeller for `claude plugin eval`.

## 0.1.0

Tomt skall i marketplace.
