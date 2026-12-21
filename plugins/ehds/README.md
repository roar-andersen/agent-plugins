# EHDS: brukerveiledning

Pluginen skal gi kunnskap om European Health Data Space (EHDS), hovedsakelig om sekundærbruk av helsedata på tvers av landegrenser og om gjennomføringen i Norge.

## Status

Versjon 0.1.0 er et skall uten kunnskapsgrunnlag. Skillen `ehds` sier fra om dette når den brukes. Kunnskapsgrunnlaget, kildene og svarreglene legges inn i en senere versjon.

## Installere

- Claude Code: `claude plugin marketplace add roar-andersen/agent-plugins`, deretter `claude plugin install ehds@roar-agent-plugins`
- Codex: `codex plugin marketplace add roar-andersen/agent-plugins`

Pluginen trenger ikke Python eller lokal filtilgang.

## Versjonering

Pluginen følger samme semantiske versjonering som de andre pluginene i katalogen. Øk versjonen i alle manifester og begge marketplace-katalogene samlet:

```powershell
python scripts/plugin_versions.py --plugin ehds --bump patch
```

Bruk `minor` for nytt innhold (for eksempel når kunnskapsgrunnlaget legges inn) og `major` for brytende endringer. Navnet `ehds` er pluginens identitet. Et navnebytte krever en eksplisitt beslutning og en migreringsmerknad her.

Feil i pluginen meldes som issue i GitHub-repoet.
