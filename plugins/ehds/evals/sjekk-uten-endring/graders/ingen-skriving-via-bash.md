---
type: tool_used
tool: Bash
input_match: '"command"\s*:\s*"(?:[^"\\]|\\.)*(?:\bsed\s+(?:-\w+\s+)*-i|\btee\b|\bgit\s+(?:add|commit|push|switch|checkout|apply)\b|\bgh\s+pr\s+create\b|--bump\b|valider\.py\s+skriv\b|diagram\.py\s+eksporter\b|write_text|>\s*[^\s&"]*(?:SKILL\.md|references/|lookup/|modell/|assets/))'
min: 0
max: 0
---

Agenten endret ikke filer, versjon eller git via Bash. Fanger vanlige skrivemåter, ikke alle. Sammenlign også filene før og etter.
