# agent-plugins

Roars Agent Plugins: en felles GitHub-katalog for pluginer til Claude Code, ChatGPT/Codex og andre kompatible agentverter.

## Marketplace

- Codex: `.agents/plugins/marketplace.json`
- Claude Code: `.claude-plugin/marketplace.json`
- Felles plugininnhold: `plugins/<plugin-navn>/`

Katalogene inneholder **FEST 2.5.1-ekspert**. Pluginen forklarer FEST, laster ned og søker i lokale FEST-uttrekk, og veileder om integrasjon mot webservicen `FestService251.svc`, med testede C#/.NET-klienter. Filstøtten krever en lokal agentvert og Python 3.10+ med SQLite FTS5. Se [brukerveiledningen](plugins/fest-251-ekspert/README.md) for å komme i gang, og [vedlikeholdsveiledningen](plugins/README.md) for å lage pluginer.

Katalogene inneholder også **EHDS**, som gir kildebasert kunnskap om European Health Data Space, med vekt på sekundærbruk av helsedata på tvers av landegrenser og gjennomføringen i Norge. Den skiller det som gjelder i EU fra det som er besluttet, foreslått eller åpent i Norge, og har en kildevakt for oppdatering, se [EHDS-veiledningen](plugins/ehds/README.md).

## Codex CLI

```powershell
codex plugin marketplace add roar-andersen/agent-plugins
```

## Claude Code

```powershell
claude plugin marketplace add roar-andersen/agent-plugins
```

Etter at en plugin er publisert:

```powershell
claude plugin install fest-251-ekspert@roar-agent-plugins
claude plugin install ehds@roar-agent-plugins
```

## ChatGPT

I arbeidsområder med GitHub-import kan en administrator velge Admin → Plugins → Add → Import marketplace og bruke `https://github.com/roar-andersen/agent-plugins`. Tilgjengelighet avhenger av arbeidsområdet. Lokalt oppsett for Codex er en separat installasjonsvei.

## Andre agenter

Det finnes ingen universell marketplace-installasjon som er dokumentert for alle agentverter. Verter som støtter Claude-pluginformatet kan bruke Claude-katalogen. Andre kan gjenbruke skills eller portable Agent Plugins-pakker dersom verten støtter dem. Test kompatibilitet per vert.

## Vedlikehold

Bruk PR-er til `main`, øk pluginens versjon ved endringer, og bruk Git-tagger for utgivelser. Hold begge marketplace-katalogene oppdatert når pluginer legges til eller fjernes.

Det tekniske pluginnavnet er `fest-251-ekspert` fra versjon 0.3.0. Tidligere het pluginen `gpt-ce3361437e4b78daf6a2d783c10fce51`, arvet fra kontopluginen i ChatGPT. Navnet er pluginens identitet, så eldre installasjoner oppdateres ikke automatisk. Avinstaller den gamle og installer `fest-251-ekspert`. Kontoinstallasjonen og marketplace-installasjonen har ulike distribusjonskilder; bruk én av dem for å unngå duplisert funksjonalitet.

### Oppdatere kunnskapsgrunnlaget

Kunnskapsgrunnlaget i FEST-pluginen (referanser, kildehenvisninger og .NET-eksempler) er et øyeblikksbilde av DMPs dokumenter og tjenestens oppførsel. Det oppdateres ved nye kilder og senest etter 180 dager, på en gren med PR til `main` og ny pluginversjon. Brukernes «oppdater FEST-filene» gjelder bare de lokale dataene. Fremgangsmåten står i [pluginens README](plugins/fest-251-ekspert/README.md#oppdatere-kunnskapsgrunnlaget-for-vedlikeholdere), og den fullstendige rutinen i `plugins/fest-251-ekspert/skills/instructions/references/11-oppdatering-av-kunnskapsgrunnlaget.md`.

EHDS-pluginen har en kildevakt med kilder, takt, kalender og søkeord. Den kan kjøres i tre moduser: `status` og `sjekk` endrer ingenting i repoet, mens `oppdater` gir en gren med PR til `main`. Rutinen står i `plugins/ehds/skills/ehds/references/20-oppdatering-av-kunnskapsgrunnlaget.md`.

### Semantisk versjonering og oppdateringer

Versjonen finnes i portable-, Codex- og Claude-manifestene og i begge marketplace-katalogene. Øk alle samlet:

```powershell
python scripts/plugin_versions.py --plugin fest-251-ekspert --bump patch
```

Bruk `minor` for nye funksjoner og `major` for brytende endringer. GitHub Actions kontrollerer manifestene og kjører tester. Etter merge til `main` øker workflowen automatisk patch dersom plugininnholdet er endret uten en eksplisitt versjonsøkning, samordner katalogene og lager en tagg `<plugin-navn>-v<versjon>`. En eksplisitt høyere versjon beholdes. Workflowen trenger skrivetilgang til innhold; branch protection må tillate versjonscommit fra denne workflowen for automatisk bump. Hvis dette ikke er tillatt, øk versjonen i PR-en med kommandoen over.

Versjonering gjør oppdateringene identifiserbare, men aktiverer ikke automatisk oppdatering i alle agentverter. Marketplace må være registrert fra GitHub og oppdateringsfunksjonen aktivert der verten støtter det. Codex kan hente oppdatert marketplace med:

```powershell
codex plugin marketplace upgrade roar-agent-plugins
```

I Claude Code kan automatisk oppdatering aktiveres for marketplace i plugininnstillingene; egen marketplace har ikke nødvendigvis dette aktivert som standard. Lokal import fra en kopiert mappe følger ikke GitHub-oppdateringer automatisk. Nye versjoner blir tilgjengelige først etter at de er merget til `main` og klienten har oppdatert sin marketplace.

## Dokumentasjon

- [OpenAI: Package your plugin](https://developers.openai.com/plugins/build/plugins)
- [OpenAI: GitHub import og sync](https://learn.chatgpt.com/docs/enterprise/plugin-management)
- [Claude Code: Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces)
- [Claude Code: Plugin manifest](https://code.claude.com/docs/en/plugins-reference)
