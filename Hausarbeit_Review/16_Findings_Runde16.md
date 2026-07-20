---
project: Oekolopoly
subproject: Hausarbeit_Review
status: active
last_updated: 2026-07-20
---

# Runde 16 — Konsistenz von Hervorhebungen (Fachbegriffe)

← zurück zu [[00_Index]]

## Fokus
Diese Runde konzentriert sich auf die Konsistenz der typografischen Hervorhebungen (`\emph{}`, `\textbf{}`) bei zentralen Fachbegriffen im Dokument. Der Fokus liegt auf den Begriffen: Guardian, Marathon-Bonus, Success Paradox(on), Black Sky Shield, Alchemist Burn und Smog-Schild.

## Regelwerk & Vorgehen
Die wissenschaftliche und dokumenteninterne Konvention lautet: **Fachbegriffe werden bei ihrer ersten Erwähnung im Fließtext (bzw. bei ihrer Definition) mit `\emph{}` hervorgehoben. Alle darauffolgenden Erwähnungen im Text verwenden die normale Schriftart.** Die Hervorhebung mit `\textbf{}` bleibt Überschriften, Absatz-Titeln und Elementen in Listen vorbehalten.

Zur Prüfung wurden alle Instanzen dieser Begriffe mittels `grep` im LaTeX-Quellcode extrahiert und die Formatierungen gemäß dieser Regel standardisiert.

## Ergebnisse: 10 Fixes durchgeführt

Es wurden 10 Abweichungen vom definierten Regelwerk (fehlende oder überflüssige `\emph{}`-Tags) identifiziert und in `docs/hausarbeit.tex` behoben:

### 1. Marathon-Bonus
- **Gefunden:** Die erste Erwähnung im Fließtext (Z. 80) wies keine Hervorhebung auf.
- **Fix:** `mittels eines Marathon-Bonus` $\rightarrow$ `mittels eines \emph{Marathon-Bonus}`

### 2. Guardian / Sovereign Guardian
- **Gefunden:** Die Erstanwendung von "Guardian" (Z. 83) war nicht hervorgehoben. Die erste Nennung des vollen Begriffs "Sovereign Guardian" (Z. 173) war ebenfalls nicht hervorgehoben. Gleichzeitig wiesen spätere Nennungen (Z. 435, 453, 585, 764) weiterhin `\emph{}` auf.
- **Fix:** Erste Nennung (Z. 83) formatiert zu `\emph{Guardian}`. Erste Nennung von Sovereign Guardian (Z. 173) formatiert zu `\emph{Sovereign Guardian}`. Spätere `\emph{}`-Tags in den Zeilen 435/436, 453, 585 und 764/765 wurden entfernt, um der "First Mention Only"-Regel zu entsprechen.

### 3. Success Paradox
- **Gefunden:** Die erste Nennung (Z. 138) war korrekt hervorgehoben (`\emph{Success Paradox}`). Eine spätere Nennung in Z. 233 war fälschlicherweise ebenfalls hervorgehoben.
- **Fix:** `\emph{Success Paradox}` in Z. 233 zu normalem `Success Paradox` geändert.

### 4. Smog-Schild
- **Gefunden:** Die erste Nennung (Z. 177) war korrekt hervorgehoben. Spätere Nennungen in Z. 929 und Z. 1096 besaßen jedoch überflüssige `\emph{}`-Auszeichnungen.
- **Fix:** `\emph{Smog-Schilds}` (Z. 929) und `\emph{Smog-Schild}` (Z. 1096) auf den regulären Schriftsatz zurückgesetzt.

### 5. Black Sky Shield & Alchemist Burn
- **Gefunden:** Diese Begriffe treten nur gebündelt innerhalb eines ASCII-Diagramms und als fettgedruckte Listeneinträge (`\textbf{}`) auf.
- **Status:** Keine Inkonsistenz festgestellt, formatierungstechnisch bereits einheitlich. Kein Fix notwendig.

## Fazit
Die typografische Hierarchie für Spiel- und Modellkonzepte ist nun über das gesamte Dokument stringenter. Fachbegriffe nutzen `\emph{}` verlässlich ausschließlich als Signalwort bei Ersteinführung.

## Status-Tabelle

| # | Kategorie | Beschreibung | Status | Maßnahme |
|---|---|---|---|---|
| 1 | Hervorhebung | `Marathon-Bonus` bei erster Nennung nicht hervorgehoben | ✅ Fixed | Z. 80 um `\emph{}` ergänzt |
| 2 | Hervorhebung | `Guardian` bei erster Nennung nicht hervorgehoben | ✅ Fixed | Z. 83 um `\emph{}` ergänzt |
| 3 | Hervorhebung | `Sovereign Guardian` bei erster Nennung nicht hervorgehoben | ✅ Fixed | Z. 173 um `\emph{}` ergänzt |
| 4 | Hervorhebung | `Sovereign Guardian` in späteren Nennungen mit `\emph{}` | ✅ Fixed | Z. 435, 453, 764 bereinigt |
| 5 | Hervorhebung | `Guardian` in späterer Nennung mit `\emph{}` | ✅ Fixed | Z. 585 bereinigt |
| 6 | Hervorhebung | `Success Paradox` in späterer Nennung mit `\emph{}` | ✅ Fixed | Z. 233 bereinigt |
| 7 | Hervorhebung | `Smog-Schild` in späteren Nennungen mit `\emph{}` | ✅ Fixed | Z. 929, 1096 bereinigt |
