---
project: Oekolopoly
subproject: Hausarbeit_Review
status: active
last_updated: 2026-07-20
---

# Runde 14 — Fußnoten-Vollständigkeit/Reihenfolge & Synonym-Konsistenz von Fachbegriffen

← zurück zu [[00_Index]]

## Nachträge aus Vorrunden (kein neuer Rundenfund, zählt nicht zu Runde 14)

| # | Problem | Fundstelle | Fix |
|---|---|---|---|
| N1 | "Umweltqualität" statt "Umweltbelastung" in der Synthese-Subsection (Abschnitt 4.5, Smog-Schild-Beschreibung) — bekannter, in Runde 13 außerhalb des Fokus liegen gelassener Punkt aus Runde 12 (dort wurde eine andere Stelle bereits korrigiert, diese hier übersehen) | Z.849 (Stand vor Fix) | → "Umweltbelastung" |

## Methode

Zwei Teil-Fokusse:
1. **Fußnoten:** Vollständigkeit und Reihenfolge aller `\footnote{}`-Vorkommen.
2. **Synonym-Konsistenz:** Fachbegriffe, die an unterschiedlichen Stellen mit verschiedenen Wörtern für dieselbe Sache bezeichnet werden (Beispiele aus der Aufgabenstellung: "Agent"/"System"/"Modell", "Simulation"/"Spiel"/"Umgebung"/"Environment"), plus gezielte Suche nach weiteren Begriffspaaren (Balance-Score/Stabilitätswert, Politik-Score/Politik-Wert, Umweltqualität/Umweltbelastung, Seed-Schreibweisen).

Geprüft per Grep über das gesamte `hausarbeit.tex` sowie gegen alle Vorrunden-Dateien (01-13, `OFFENE_PUNKTE.md`, `ERLEDIGT.md`, `99_Findings_Master.md`) zur Dedup.

## Fußnoten-Befund

Das Dokument enthält **keine einzige** `\footnote{}`-Anweisung (`grep -i "footnote|Fußnote"` → 0 Treffer). Referenzen laufen ausschließlich über `\bibitem`/Autor-Jahr-Zitation (`thebibliography`), nicht über Fußnoten. Damit ist die Dimension "Fußnoten-Vollständigkeit/Reihenfolge" strukturell gegenstandslos — **0 Funde**, kein Fehlen und keine Reihenfolge zu prüfen, da das Stilmittel im Dokument gar nicht verwendet wird.

## Synonym-Konsistenz-Befunde

| # | Problem | Fundstelle | Status |
|---|---|---|---|
| 1 | `TUNER_ENV_LOW` wurde bei seiner Definition als "kritischer Schwellenwert der **Umweltqualität**" beschrieben, obwohl dieselbe Zustandsvariable im gesamten übrigen Dokument (Legende, `fig:phase`, Abschnitt 4.3) durchgängig als "**Umweltbelastung**" bezeichnet wird — exakt dasselbe Inkonsistenz-Muster wie der bereits in Runde 12 gefixte Fund, hier aber eine bislang übersehene weitere Stelle | Z.769 | ✅ Fixed → "Umweltbelastung" |
| 2 | "**Stabilitätswerte** über 10,00" als einmaliges Synonym für "Balance-Score" innerhalb desselben Aufzählungspunkts (Sensitivitätsanalyse, `TUNER_QOL_TARGET`), der im unmittelbar folgenden Satz für dieselbe Kennzahl korrekt "Balance-Score" verwendet — Begriff "Stabilitätswert" kommt sonst nirgends im Dokument vor | Z.797 | ✅ Fixed → "Balance-Score" |
| 3 | Uneinheitliche Schreibweise "Trainings-Seed" (mit Bindestrich, Z.90/627/631) vs. "Trainingsseeds" (ohne Bindestrich, Z.1006/1013) vs. "Zufallsseeds" (Z.839) für dasselbe Konzept | Z.90, 627, 631, 839, 1006, 1013 | ⚠️ Dokumentiert, nicht gefixt — reine Orthographie-Variante (kein inhaltliches Missverständnis möglich), >5 verteilte Stellen, analog zum bereits akzeptierten R5-#8-Muster (geschütztes Leerzeichen uneinheitlich) niedrige Priorität für Blind-Fix |

Geprüfte, aber unauffällige Begriffsfelder (keine Funde):
- **Agent/System/Modell:** "Modell" bezeichnet durchgängig das Ökolopoly-Simulationsmodell (Vester), "System" bezeichnet je nach Kontext entweder die gesteuerte Umgebung (konsistent mit "Environment", z.B. Z.544) oder — nach expliziter Einführung in Abschnitt 3.4 ("Gesamtsystem zur Systemsteuerung", Z.538) — die dreischichtige Agenten-Architektur selbst (Z.703); beide Verwendungen sind an ihrer jeweiligen Stelle durch vorherigen Kontext eindeutig disambiguiert, keine Vermischung mit "Agent" (RL-Lernkomponente) gefunden.
- **Simulation/Spiel/Umgebung/Environment:** "Spiel" wird konsequent nur für das ursprüngliche Brettspiel/Konzept nach Vester verwendet, "Simulation"/"Umgebung"/"Environment" konsequent nur für die RL-Implementierung (Gymnasium-Wrapper) — Sutton-&-Barto-Terminologie korrekt und konsistent durchgehalten.
- **Politik-Score vs. Politik-Wert:** Beide Begriffe koexistieren (Z.484/488/499 "Politik-Wert" $p$, Z.678 "Politik-Score"), aber die zugrundeliegende Diskrepanz (Score 26,00 außerhalb des Wertebereichs $p\in[0,10]$) ist bereits seit Runde 1 als TODO-Kommentar im Text dokumentiert und in [[OFFENE_PUNKTE]] als offener Punkt geführt — kein neuer Fund.
- Intro-Satz (Z.121, "Interaktionen zwischen Wirtschaftswachstum, **Umweltqualität**, Lebensqualität, Bildung...") beschreibt die allgemeine Konzept-Ebene des Originalspiels nach Vester (1984), nicht die spezifische Zustandsvariable — bewusst nicht analog zu Fund #1 gefixt, da unklar ist, ob hier tatsächlich dieselbe Größe gemeint ist oder Vesters eigene, andere Begriffswahl für den ursprünglichen Lebensbereich zitiert wird. Als Grenzfall vermerkt, nicht gezählt.

## Ergebnis

- **Nachtrag (Runde 12/13):** 1 gefixt (Z.849, siehe oben — zählt nicht zu Runde 14).
- **Neue Runde-14-Funde:** 3 (2 gefixt, 1 dokumentiert/nicht gefixt).
- Fußnoten-Dimension: strukturell 0 Funde (kein `\footnote{}` im Dokument vorhanden).

## Kompilierung
2× `pdflatex` durchgelaufen, Exit-Code 0, keine `! `-Fehler/Emergency-Stop im Log.
