---
project: Oekolopoly
subproject: Hausarbeit_Review
status: active
last_updated: 2026-07-20
---

# Runde 15 — Dezimaltrennzeichen-Konsistenz & Kapitel-/Abschnitts-Überschriften-Hierarchie

← zurück zu [[00_Index]]

## Fokus
Zwei eng abgegrenzte Dimensionen, beide erstmals gezielt in dieser Tiefe geprüft:
- **A) Dezimaltrennzeichen:** Systematische Grep-Suche (`[0-9]\.[0-9]`) über das gesamte Dokument nach versehentlichen englischen Punkt-Dezimaltrennern in Fließtext, Messwerten, Statistiken und Parameterwerten (Code-Listings, Dateipfade, Versionsnummern, URLs ausgenommen).
- **B) Überschriften-Hierarchie:** Vollständige Extraktion aller `\section`/`\subsection`/`\subsubsection`/`\chapter`-Befehle zur Prüfung auf übersprungene Nummerierungstiefen und uneinheitliche Groß-/Kleinschreibung.

## Vorgehen
1. `grep -n '[0-9]\.[0-9]' hausarbeit.tex` — alle 40 Treffer im Dokument einzeln klassifiziert.
2. `grep -n '\(section\|subsection\|subsubsection\|chapter\)\*\?{' hausarbeit.tex` — vollständige Gliederungsstruktur extrahiert (24 Überschriften).
3. Zusätzliche Prüfung auf `\begin{lstlisting}`/`\begin{verbatim}` — nur ein einziges `verbatim`-Block (ASCII-Architekturdiagramm, Abschnitt 3.3), enthält keine Zahlen.
4. Gezielter Zweit-Grep auf Prozentnotation mit Punkt-Dezimalstellen (`[0-9]+\.[0-9]+\s*\\?%`) — keine Treffer.

## Ergebnis A) Dezimaltrennzeichen: 0 neue Funde

Alle 40 Grep-Treffer für `\d.\d` im Dokument sind einer der folgenden unproblematischen Kategorien zuzuordnen:
- **Abschnittsverweise** (`Abschnitt~4.1`, `Abschnitt 2.2` etc., >20 Stellen) — Nummerierungspunkt, kein Dezimaltrenner, in deutscher Fachliteratur korrekt.
- **Datumsangaben** (`24.07.2026`, `29.07.2025`) — deutsches Datumsformat mit Punkt ist korrekt.
- **LaTeX-Technikparameter** (`margin=2.5cm`, `\includegraphics[width=0.6\textwidth]`, `\vspace{1.5cm}`) — Code/Technik, kein Fließtext, Punkt korrekt/notwendig.
- **arXiv-IDs** (`arXiv:2004.00980`, `arXiv:1707.06347`) — technische Kennung, kein Dezimaltrenner.
- **Mathematische Werte** ($B = 15{,}7576$ Z.534/1005, $26{,}00$ Z.678) — bereits durchgängig in der korrekten deutschen `{,}`-Schreibweise, keine englischen Punkte gefunden.

Alle bereits im Dokument vorhandenen numerischen Kennzahlen im Fließtext (Balance-Score, Politik-Score, Seed-/Sweep-Werte) verwenden konsequent die deutsche Kommaschreibweise `{,}` innerhalb von Math-Mode. Kein einziger englischer Dezimalpunkt bei einem tatsächlichen Zahlenwert im Fließtext gefunden. Ergebnis deckt sich mit den bereits in Runde 5 (R5-#6, Kommastellen-Inkonsistenz zwischen zwei Tabellen — eine dokumentierte Stilfrage, kein Dezimaltrennzeichen-Fehler) und Runde 7 (Zahlen-/Statistik-Konsistenz, 0 Funde) geprüften Bereichen; keine Überschneidung, da dort andere Aspekte (Tabellenvergleich, Rundung) im Fokus standen.

## Ergebnis B) Überschriften-Hierarchie: 0 neue Funde

Vollständige Gliederung (24 Überschriften, `\section*` für Abstract/Erklärung zur KI-Nutzung ausgenommen von der Nummerierung):

```
\section*{Abstract}
\section{Einleitung}
\section{Theoretischer Hintergrund & Stand der Technik}
  \subsection{Das kybernetische Planspiel Ökolopoly (Vester)}
  \subsection{Menschliche Baseline und das Success Paradoxon}
  \subsection{Grundlagen des Reinforcement Learnings}
  \subsection{Implementierung als Gymnasium-Umgebung und Wrapper-Konzepte}
  \subsection{Deep Reinforcement Learning Algorithmen (PPO & LSTM)}
  \subsection{Monte Carlo Tree Search (MCTS)}
  \subsection{Safe Reinforcement Learning & Shielding (Guardian)}
\section{Methodik}
  \subsection{Problemdefinition & Kybernetische Systemmodellierung}
  \subsection{Das Ökolopoly-Optimierungsparadoxon & Die Marathon-Bonus-Lösung}
  \subsection{Dreischichtige Hybrid-Architektur (EVO 13)}
\section{Ergebnisse & Diskussion}
  \subsection{Konvergenz zum kybernetischen Optimum}
  \subsection{Robuste Validierung & Störungsresilienz}
  \subsection{Phasenraumanalyse und Trajektorien}
  \subsection{Sensitivitätsanalyse der Systemschwellenwerte}
  \subsection{Synthese: Rückbezug auf die Forschungsleitfragen}
\section{Kritische Reflexion}
  \subsection{Methodik- und Datenkritik}
\section{Fazit und Ausblick}
\section*{Erklärung zur KI-Nutzung}
```

- **Nummerierungstiefe:** Kein einziger Sprung gefunden. Jede `\subsection` folgt direkt auf ein vorangehendes `\section` derselben Ebene; `\subsubsection` wird im gesamten Dokument nicht verwendet, entsprechend kann auch kein `\section → \subsubsection`-Sprung (unter Auslassung von `\subsection`) auftreten. Struktur ist durchgängig zweistufig (Kapitel/Section → Section/Subsection) und konsistent.
- **Groß-/Kleinschreibung:** Alle Überschriften sind in deutscher Standardgroßschreibung (jedes Substantiv groß, Konjunktionen/Präpositionen wie "und", "zum", "als", "vom" klein), keine gemischte Titelcase-vs-Satzanfangsgroßschreibung-Inkonsistenz gefunden — im Deutschen sind beide Konventionen wegen der Substantivgroßschreibung optisch kaum unterscheidbar und werden hier einheitlich gehandhabt. Kein Wechsel zwischen z.B. rein englischem Titlecase und deutscher Groß-/Kleinschreibung.
- **Sonderzeichen-Konsistenz:** `\&` in Überschriften wird durchgängig als `\&` geschrieben (Abstract-Titel-Ausnahme nicht relevant), keine Mischung `\&`/`und` innerhalb derselben Ebene beobachtet, die auf einen Fehler hindeuten würde (unterschiedliche Verwendung von "&" vs. ausgeschriebenem "und" ist stilistisch, nicht strukturell, und wurde in keiner Vorrunde als Fund gewertet).

## Nebenbefund (kein Fokus-Fund, nur erwähnt)
Keiner. Beim Durchgehen des Fließtexts entlang der Grep-Treffer ist kein offensichtlicher handwerklicher Fehler außerhalb der beiden Fokus-Dimensionen aufgefallen.

## Fazit
**0 neue Funde** (A: 0, B: 0), **0 Fixes**. Das Dokument war in beiden geprüften Dimensionen bereits vollständig konsistent — vermutlich Resultat der in Runde 5 (Kapitel-Terminologie, geschütztes Leerzeichen) und Runde 1 (Grundformatierung) bereits geleisteten Vorarbeit. Ehrliches Nullergebnis, keine künstliche Auffüllung.

## Status-Tabelle

| # | Kategorie | Beschreibung | Status |
|---|---|---|---|
| — | A (Dezimaltrenner) | Keine Funde | — |
| — | B (Überschriften-Hierarchie) | Keine Funde | — |
