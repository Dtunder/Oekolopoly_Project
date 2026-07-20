---
project: Oekolopoly
subproject: Hausarbeit_Review
status: active
last_updated: 2026-07-20
---

# Runde 5 — Formalia-Nachlese (bisher unsystematisch geprüfte Kategorien)

← zurück zu [[00_Index]]

Methode: 1x Agent, vollständiger Re-Read von `hausarbeit.tex` (1206 Zeilen) in Chunks, gezielt gegen Kategorien geprüft, die in Runde 1-4 noch nicht systematisch abgesucht wurden (Einheiten, Tabellen-vs-Fließtext-Zahlenabgleich, Fußnoten, Abkürzungsverzeichnis, Kapitelnummerierung, Fett/Kursiv-Konsistenz, Anführungszeichen-Stil, Kommastellen-Konsistenz). Jeder Fund gegen [[99_Findings_Master]] und alle 4 Runden-Dateien abgeglichen — nur neue Punkte gelistet.

## Ergebnis

| # | Fund | Status | Kategorie | Beleg |
|---|---|---|---|---|
| 1 | "Kapitel 4.X" statt "Abschnitt 4.X" für Unterabschnitts-Verweise (8 Stellen: Z.93-94, 526, 853, 999, 1001, 1023, 1073, 1080) — Dokument nennt durchgängig `Kapitel N` nur für die sechs Hauptkapitel (1-6) und `Abschnitt N.M` für Unterabschnitte (Abschnitt 2.1, 2.2, 3.2, 4.2, 4.3, 4.4, 5.1 etc.), aber bei Verweisen auf 4.1/4.2/4.4 wurde acht Mal "Kapitel" statt "Abschnitt" verwendet. | ✅ Fixed | Kapitel-Nummerierung/Terminologie | Vor/Nach-Vergleich: `Kapitel~4.1` → `Abschnitt~4.1` etc., zugleich `~` (geschütztes Leerzeichen) vereinheitlicht |
| 2 | Fehlerhafte Anführungszeichen: "Störungsresilienz" (Z.665) nutzt gerade ASCII-Anführungszeichen statt der im restlichen Dokument durchgängig genutzten deutschen Typografie-Anführungszeichen „…" (vgl. Z.215 „Ballungsgebiete in der Krise", „Papiercomputer"). | ✅ Fixed | Anführungszeichen-Stil | Z.665: `"Störungsresilienz"` → `„Störungsresilienz"` |
| 3 | Uneinheitliche Prozent-Notation: "$100\%$" (Z.680, reines Mathe-Mode-Literal ohne schmales Leerzeichen) vs. "100\,\%" (Z.831) bzw. "83\,\%" (Z.636) an inhaltlich gleichwertigen Stellen im selben Kapitel. | ✅ Fixed | Zahlen-/Notationskonsistenz | Z.680: `$100\%$` → `100\,\%` |
| 4 | Abkürzung "DRL" wird bei ihrer ersten Verwendung (Z.189, Einleitung) nicht ausgeschrieben, obwohl das Dokument bei allen anderen zentralen Abkürzungen (PPO, LSTM, MCTS, MDP) die Langform bei Ersteinführung angibt. | ✅ Fixed | Abkürzungen | Z.189: „…Optimierungs- und DRL-Verfahren." → „…Optimierungs- und Deep-Reinforcement-Learning-Verfahren (DRL)." |
| 5 | Begriff "Smog-Schild" wird bei seiner allerersten Nennung in der Einleitung (Z.177, Forschungsleitfrage 3) nicht hervorgehoben, obwohl er später im Dokument (Z.920, 1090) durchgängig mit `\emph{}` ausgezeichnet wird — analog zu "Success Paradox" und "Sovereign Guardian", die bei Ersteinführung emphasiert werden. | ✅ Fixed | Fett/Kursiv-Konsistenz | Z.177: `Smog-Schild` → `\emph{Smog-Schild}` |
| 6 | Kommastellen-Inkonsistenz: Balance-Score $B$ wird in Tabelle~\ref{tab:seeds} mit 4 Nachkommastellen berichtet (15,7576 / 15,4545), in Tabelle~\ref{tab:sweep} für dieselbe Kennzahl jedoch nur mit 2 Nachkommastellen (13,94 / 11,82 / 10,30 / 8,48). | ⚠️ Offen | Kommastellen-Konsistenz | Methodisch vertretbar (Sweep-Tabelle mittelt über N=31 Läufe, Seed-Tabelle zeigt exakte Peak-Werte) — keine blinde Vereinheitlichung ohne Rücksprache, da Rundung Information verändern würde |
| 7 | Kein Abkürzungsverzeichnis trotz intensiver Nutzung von PPO, LSTM, MCTS, MDP, RL, DRL, AP, DQN, UCT über das gesamte Dokument. | ⚠️ Offen | Abkürzungsverzeichnis | Strukturelle Ergänzung (neues Verzeichnis vor Kapitel 1), Umfang/Aufwand ist Team-Entscheidung |
| 8 | Uneinheitliche Nutzung des geschützten Leerzeichens `~` vor Kapitel-/Abschnittsnummern: teils `Abschnitt~2.1`, teils `Kapitel 4.2` (ohne `~`) — durchzieht das ganze Dokument, zu viele Einzelstellen (>20) für eine risikofreie Blind-Korrektur in dieser Runde. | ⚠️ Offen | Formatierungskonsistenz | Bei Fund #1 mitkorrigiert, wo ohnehin editiert wurde; übrige Stellen unverändert |
| 9 | Zwei Konventionen für "Durchschnitt" im selben Dokument: Fließtext in Abschnitt 4.2 schreibt "Durchschnittlich überlebte Runden" aus, Tabellenköpfe in Abschnitt 4.4 (Tabelle~\ref{tab:sweep}) nutzen das Symbol "Ø". | ⚠️ Offen | Tabellen-vs-Fließtext-Konsistenz | Stilfrage, beide Varianten korrekt; keine eigenmächtige Vereinheitlichung von Tabellenköpfen |
| 10 | Terminologie-Drift bei der Bezeichnung der 31 Testläufe: "31 unterschiedliche Simulationsumgebungen" (Abschnitt 4.2), "31 Störszenarien" (Abschnitt 5.1), "$N=31$ ... Durchläufe" (Tabellenbeschriftung 4.4) — drei Bezeichnungen für dieselbe Testmenge. | ⚠️ Offen | Terminologiekonsistenz | Bedeutungsgleich, keine harte Inkonsistenz; nur zur Vollständigkeit dokumentiert |

## Zusammenfassung
- **10** neue Funde, alle gegen die volle Historie (Runde 1-4 + Master + alter 67-Befund-Hub) dedupliziert.
- **5** direkt gefixt (klare handwerkliche Fehler: Terminologie, Anführungszeichen, Notation, Abkürzung, Hervorhebung).
- **5** bewusst offen gelassen (methodische/Stil-Entscheidungen, kein eindeutiger Fehler oder zu pervasiv für risikoarme Blind-Korrektur).
- PDF nach den Fixes 2x neu kompiliert: 25 Seiten, keine Fehler (nur bereits vorher vorhandene Overfull/Underfull-hbox-Warnungen, unverändert gegenüber Vorrunden).
