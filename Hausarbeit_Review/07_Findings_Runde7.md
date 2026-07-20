---
project: Oekolopoly
subproject: Hausarbeit_Review
status: closed
last_updated: 2026-07-20
---

# Runde 7 — Zahlen-/Statistik-Konsistenz-Fokus (0 Funde)

← zurück zu [[00_Index]]

Methode: Vollständiger Re-Read von `hausarbeit.tex` (1207 Zeilen) in 3 Chunks, gezielt
auf Zahlen-/Statistik-Konsistenz geprüft: Übereinstimmung von Fließtext-Zahlen mit
Tabellen/Diagrammen, Konsistenz von Mittelwerten/Standardabweichungen/Prozentangaben
über mehrere Erwähnungen derselben Metrik hinweg, Rundungsfehler, Einheiten. Zusätzlich
gezielte Grep-Querschnitte über alle numerischen Kernwerte (`15,7576`, `15,4545`,
`10,61`, `8,48`, `11,82`, `13,94`, `10,30`, `26,00`, `847`, `30 Runden`, Prozentangaben,
Politik-/Lebensqualitäts-Wertebereiche), um jede Wiederholung derselben Kennzahl im
gesamten Dokument gegenüberzustellen. Jeder geprüfte Wert wurde gegen
[[99_Findings_Master]], [[OFFENE_PUNKTE]], [[ERLEDIGT]] und alle sechs Runden-Dateien
abgeglichen.

## Ergebnis: 0 neue Funde

Nach sechs Vorrunden (80 Funde, 52 gefixt) mit Runde 3 (Zahlen-Konsistenz-Fokus) und
Runde 5 (u.a. Kommastellen-/Prozent-Notation-Fokus) bereits gezielt auf genau diese
Dimension geprüft, ergab der siebte Durchgang mit demselben Fokus **keine einzige neue
Zahlen-/Statistik-Inkonsistenz**. Konkret verifiziert (alle konsistent, keine
Abweichung gefunden):

- **$B_{\max} = 15{,}7576$:** Rechnerisch korrekt aus $p_{\max}+3\cdot N_{\max}=10+42=52$,
  $B_{\max}=520/33=15{,}7575\overline{75}\approx 15{,}7576$ (korrekt gerundet). Wert
  taucht identisch in Abstract, Tabelle~\ref{tab:seeds}, Abschnitt 4.1, 4.5, 5.1 und
  Fazit auf — durchgängig gleicher Wert.
- **Tabelle~\ref{tab:seeds} (6 Seeds):** 5× $B=15{,}7576$, 1× (Seed 32) $B=15{,}4545$ —
  Fließtext ("fünf der sechs Seeds, 83\,\%") stimmt exakt mit der Tabelle überein
  ($5/6=83{,}\overline{3}\,\% \to 83\,\%$ korrekt gerundet).
  Alle sechs Seeds (17, 31, 32, 33, 34, 42) erreichen laut Tabelle 30/30 Runden — deckt
  sich mit "sechs unabhängige Trainingsläufe" im Fließtext.
- **Robustheits-Checkpoint (31 Umgebungen):** $30{,}00$ überlebte Runden, $100\,\%$
  Überlebensrate, $B\approx 10{,}61$ — an allen vier Fundstellen (Abstract, Abschnitt
  4.2, Abschnitt 4.5, Abschnitt 5.1) identisch wiederholt.
- **Politik-Score $26{,}00$:** weiterhin einzige Erwähnung, bereits seit Runde 1/4 mit
  TODO-Kommentar zur Verifikation markiert (Wertebereich $p\in[0,10]$) — kein neuer
  Fund, unverändert offen.
- **Tabelle~\ref{tab:sweep} (7 Konfigurationen, $N=31$):** Alle Ø-Balance-Werte
  (13,94 / 13,94 / 11,82 / 11,82 / 10,30 / 8,48 / 8,48) stimmen exakt mit den im
  Fließtext genannten Werten überein, inkl. der Abfolge "Erhöhung des
  MCTS\_POL\_LIMIT von 5 auf 8 bzw. 10 reduziert die Balance auf 11,82 bzw. 10,30"
  (Zeilen mit QOL=17, ENV=10: 13,94 → 11,82 → 10,30 — exakt wie in der Tabelle).
  "Alle sieben getesteten Konfigurationen" (Varianz-Aussage Z.809) stimmt mit den 7
  Tabellenzeilen überein.
- **847 Aktionskombinationen:** Konsistent an beiden Fundstellen (Aktionsraum-Definition
  Abschnitt 2.4, Simple-Wrapper-Beschreibung Abschnitt 2.4) — identischer Zahlenwert,
  nur die qualitative Zuschreibung unterscheidet sich leicht (bereits als R3-#12
  dokumentiert, kein Zahlenfehler).
- **"30 Runden"-Zeithorizont:** Nach den Terminologie-Fixes aus Runde 3/4 (Jahr→Runden)
  durchgängig konsistent an allen Fundstellen (Einleitung, Abschnitt 2.1, 2.4, 4.1-4.3,
  Fazit).
- **Prozent-Notation:** "100\%ige" (Abstract, Fazit) vs. "100\,\%" (Abschnitt 4.2/4.5)
  vs. "83\,\%" (Abschnitt 4.1) — geprüft, aber kein neuer Fund: Die adjektivische Form
  "100\%ige Überlebensrate" folgt einer anderen grammatikalischen Konstruktion
  (Suffix "-ige" direkt angehängt) als die freistehenden Prozentwerte, für die Runde 5
  bereits das schmale Leerzeichen vereinheitlicht hat (Z.680). Kein harter
  Zahlen-/Einheitenfehler, rein orthografische Feinheit außerhalb des Rundenfokus.
- **Varianz $\sigma^2=0{,}00$ (überlebte Runden und Balance):** Bereits seit Runde 2
  (#11) als plausibel, aber nicht tabellarisch belegt dokumentiert — unverändert offen,
  kein neuer Fund.

Keine der geprüften Zahlen wich zwischen zwei Erwähnungen ab, keine Rundungsfehler
gefunden, keine Einheiten-Inkonsistenz entdeckt. Es wurde bewusst keine künstliche
Auffüllung vorgenommen — die ehrliche Ausbeute dieser Runde ist **0**.

## Fixes

Keine — da keine neuen Funde, keine Textänderungen in `hausarbeit.tex` in dieser Runde.

## Kompilierung

`hausarbeit.tex` unverändert 2x mit MiKTeX pdflatex neu kompiliert (reiner Health-Check,
keine Textänderungen): **25 Seiten, keine Errors** (nur die aus Vorrunden bekannten
harmlosen Overfull/Underfull-hbox-Warnungen, unverändert).

## Zusammenfassung
- **0** neue Funde (Zahlen-/Statistik-Fokus, gegen volle 6-Runden-Historie dedupliziert)
- **0** Fixes
- PDF: 25 Seiten, keine Errors
