# Mermaid-maler

Ferdige diagrammer for spørsmål som ikke passer i arkitekturmodellen. Ta en mal med `python scripts/diagram.py mal <navn>` fra skillmappen, eller kopier blokken. Aktørene, løsningene og flytene i målbildet tegnes fra modellen med `diagram.py mermaid <visning>`. Reglene står i `references/19-arkitektur-diagrammer-og-formidling.md`.

Datoen «Status per» skal være kunnskapsdatoen. `valider.py` kontrollerer den. Endrer du innholdet i en mal, kontrollerer du det mot påstandene under diagrammet.

## `tidslinje`: Når gjelder reglene?

```mermaid
---
config:
  theme: base
  themeVariables:
    cScale0: "#DCE6F2"
    cScaleLabel0: "#111111"
  timeline:
    disableMulticolor: true
---
timeline
  title EHDS i EU. Status per 21.12.2026. Gjelder ikke i Norge før EØS-innlemmelse og lov
  25.3.2025 : Forordningen trer i kraft
  26.3.2027 : Hovedregelen for anvendelse : Frist for å melde tilgangsorganer : Frist for Kommisjonens gjennomføringsrettsakter
  26.3.2029 : Reglene om sekundærbruk anvendes
  26.3.2031 : Fem datakategorier til, blant annet genetiske data
  26.3.2035 : Tredjeland kan bli autoriserte deltakere
```

Påstander: {EU-LOV-001} {EU-TID-001} {EU-TID-002} {EU-TID-003} {EU-TID-004} {EU-TID-005} {EU-TID-006} {NO-LOV-001}

## `saksgang`: Hvordan behandles en søknad om datatillatelse?

```mermaid
---
title: "Fra søknad til data etter EHDS"
---
sequenceDiagram
  autonumber
  actor S as Søker
  participant H as Tilgangsorgan
  participant D as Dataholder
  participant A as Sikkert analyserom
  Note over S,A: Besluttet i EU, anvendes fra 26.3.2029. Status per 21.12.2026.<br/>Gjelder ikke i Norge før EØS-innlemmelse og lov.
  S->>H: Søknad om datatillatelse
  opt Søknaden er ufullstendig
    H->>S: Varsel om mangler
    S->>H: Fullfører innen fire uker
  end
  H->>S: Vedtak innen 3 måneder fra komplett søknad (kan forlenges med 3)
  opt Tillatelse er gitt
    H->>D: Ber straks om data
    D->>H: Leverer innen 3 måneder (kan forlenges med 3)
    H->>A: Gjør data tilgjengelige innen 2 måneder etter mottak
    S->>A: Analyserer
    A->>S: Bare ikke-personlige data kan lastes ned
  end
```

Påstander: {EU-ACCESS-101} {EU-ACCESS-102} {EU-ACCESS-105} {EU-PERS-005} {EU-TID-002} {NO-LOV-001}. Hurtigprosedyren {EU-ACCESS-103}, tiltrodd dataholder og en lengre frist fra tilgangsorganet er ikke med. Se `references/05-soknad-tillatelse-og-foresporsel.md`.

## `veivalg`: Tillatelse eller statistikk?

```mermaid
---
title: "Hvilken vei til data etter EHDS?"
---
flowchart TB
  start(["Du trenger helsedata til et tillatt formål"]) --> valg{"Holder det med et anonymisert statistisk svar?"}
  valg -->|"Ja"| foresporsel["Forespørsel om helsedata<br/>(art. 69)"]:::besluttet
  valg -->|"Nei"| soknad["Søknad om datatillatelse<br/>(art. 67 og 68)"]:::besluttet
  foresporsel --> svar["Vurdering innen 3 måneder fra mottak.<br/>Svar om mulig innen 3 måneder til"]:::besluttet
  soknad --> vedtak["Vedtak innen 3 måneder fra komplett søknad.<br/>Kan forlenges med 3 måneder"]:::besluttet
  svar --> statistikk["Du får statistikk, ikke tilgang til dataene bak"]:::besluttet
  vedtak --> spe["Du får tilgang i et sikkert analyserom"]:::besluttet
  merknad["Besluttet i EU, anvendes fra 26.3.2029. Status per 21.12.2026.<br/>Gjelder ikke i Norge før EØS-innlemmelse og lov."]:::merknad
  classDef besluttet fill:#428A4F,stroke:#428A4F,color:#ffffff
  classDef merknad fill:#ffffff,stroke:#999999,color:#333333,stroke-dasharray:3 3
```

Påstander: {EU-ACCESS-101} {EU-ACCESS-107} {EU-ACCESS-108} {EU-PERS-005} {EU-TID-002} {NO-LOV-001}

## `tilstander`: Hvilke tilstander kan søknaden og tillatelsen ha?

```mermaid
---
title: "Livsløpet til en datatillatelse etter EHDS"
---
stateDiagram-v2
  state "Ufullstendig søknad" as ufullstendig
  state "Under vurdering" as vurdering
  state "Ingen tillatelse" as ingen
  state "Statistisk svar i stedet" as statistikk
  state "Tillatelse gjelder" as gjelder
  state "Tillatelse utløpt" as utlopt
  [*] --> vurdering : Komplett søknad
  [*] --> ufullstendig : Mangler noe
  ufullstendig --> vurdering : Fullført innen fire uker
  ufullstendig --> ingen : Ikke fullført
  vurdering --> ingen : Avslag
  vurdering --> statistikk : Vilkår for tillatelse mangler, søkeren godtar statistikk
  vurdering --> gjelder : Innvilget
  gjelder --> gjelder : Forlenget én gang, høyst ti år
  gjelder --> utlopt : Etter høyst ti år
  utlopt --> [*] : Data slettet innen seks måneder
  note right of vurdering
    Besluttet i EU, anvendes fra 26.3.2029.
    Status per 21.12.2026. Gjelder ikke i Norge
    før EØS-innlemmelse og lov.
  end note
```

Påstander: {EU-ACCESS-101} {EU-ACCESS-102} {EU-ACCESS-104} {EU-ACCESS-106} {EU-TID-002} {NO-LOV-001}. Tilbakekall etter håndheving {EU-ACCESS-112} er ikke med.

## `spor`: Kanal og spor i Norge

```mermaid
---
title: "Kanal og spor: hva er avklart?"
config:
  flowchart:
    subGraphTitleMargin:
      top: 4
      bottom: 28
---
flowchart LR
  subgraph kanal["Kanal: hvor søknaden sendes"]
    portal["helsedata.no<br/><i>Gjeldende · I bruk</i>"]:::gjeldende
    eu["HealthData@EU<br/><i>Eksternt EU-system</i>"]:::ekstern
  end
  subgraph regler["Spor: reglene søknaden behandles etter"]
    nasjonalt["Nasjonale regler<br/><i>Gjeldende. Foreslått videreført</i>"]:::gjeldende
    ehds["EHDS-forordningen<br/><i>Besluttet i EU. Gjelder ikke i Norge ennå</i>"]:::besluttet
  end
  portal -->|"I dag"| nasjonalt
  portal -.->|"Åpent"| ehds
  eu -.->|"Åpent"| nasjonalt
  eu -.->|"Åpent"| ehds
  merknad["Status per 21.12.2026. Forordningen gjelder ikke i Norge<br/>før EØS-innlemmelse og lov."]:::merknad
  classDef gjeldende fill:#2E6B3F,stroke:#2E6B3F,color:#ffffff
  classDef besluttet fill:#428A4F,stroke:#428A4F,color:#ffffff
  classDef ekstern fill:#5B6B7F,stroke:#5B6B7F,color:#ffffff
  classDef merknad fill:#ffffff,stroke:#999999,color:#333333,stroke-dasharray:3 3
```

Det åpne spørsmålet er om kanalen avgjør sporet. Påstander: {NO-DAG-007} {NO-SPOR-001} {NO-SPOR-002} {NO-LOV-001}
