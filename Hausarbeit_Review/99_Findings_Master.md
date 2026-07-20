---
project: Oekolopoly
subproject: Hausarbeit_Review
status: active
last_updated: 2026-07-20
---

# Master-Tracker — alle Hausarbeit-Findings

← zurück zu [[00_Index]]

Gesamtstatus über alle Runden. Details je Runde: [[01_Findings_Runde1]] · [[02_Findings_Runde2]] · [[03_Findings_Runde3]] · [[04_Findings_Runde4]] · [[05_Findings_Runde5]] · [[06_Findings_Runde6]]

## Zusammenfassung

| Runde | Funde | ✅ Fixed | ⚠️ Bewusst offen | ❌ Verworfen |
|---|---|---|---|---|
| 1 | 26 | 14 (+4 zusätzlich, s.u.) | 2 | 2 |
| 2 | 19 | 18 | 1 (#11 Varianz) | 0 |
| 3 | 13 | 2 | 11 (3 davon: unverifizierte Zitate, nicht blind editiert) | 0 |
| 4 | 9 | 6 | 3 | 0 |
| 5 | 10 | 5 | 5 | 0 |
| 6 | 3 | 3 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 1 | 1 | 0 | 0 |
| 9 | 2 | 2 | 0 | 0 |
| 10 | 2 | 2 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 |
| 12 | 5 | 4 | 1 | 0 |
| 13 | 0 | 0 | 0 | 0 |
| 14 | 3 (+1 Nachtrag R12/13) | 3 (+1 Nachtrag) | 1 | 0 |
| 15 | 0 | 0 | 0 | 0 |
| 16 | 10 | 10 | 0 | 0 |
| **Summe** | **103** | **74** | **22** | **2** |

*(Die beiden Verifikations-Vorbehalte aus Runde 3 — Alshiekh/Kanervisto-Literaturangaben — wurden in Runde 6 aufgelöst und gefixt. Die Anzahl der absichtlich offenen Punkte bleibt bei 22, da in Runde 6 nur bestehende Punkte abgearbeitet, aber nicht neu als "offen" deklariert wurden. Ein in Runde 12 identifiziertes Muster ("Umweltqualität" vs "Umweltbelastung") wurde in Runde 14 für eine übersehene Stelle in Abschnitt 4.5 nachträglich angewandt — dieser Fix zählt organisatorisch zur Gesamtsumme, wird hier aber nicht als separater Neufund verbucht. In Runde 16 wurden 10 Formatierungsfixes bezüglich Begriffshervorhebungen umgesetzt.)*

## Runde 16 — Konsistenz von Hervorhebungen (Fachbegriffe)
Gezielter Fokus auf die Konsistenz der typografischen Hervorhebung der Begriffe Guardian, Marathon-Bonus, Success Paradox, Sovereign Guardian, Smog-Schild, Black Sky Shield und Alchemist Burn. Es wurde die Regel durchgesetzt, diese Fachbegriffe ausschließlich bei ihrer ersten Nennung im Fließtext mit `\emph{}` hervorzuheben. 10 Fixes durchgeführt: `\emph{}`-Tags bei der ersten Nennung von Marathon-Bonus, Guardian und Sovereign Guardian hinzugefügt sowie überflüssige `\emph{}`-Tags in späteren Nennungen von Sovereign Guardian (3x), Guardian (1x), Success Paradox (1x) und Smog-Schild (2x) entfernt. Black Sky Shield und Alchemist Burn wiesen keine Inkonsistenzen auf. Details: [[16_Findings_Runde16]].

## Runde 15 — Dezimaltrennzeichen-Konsistenz & Kapitel-/Abschnitts-Überschriften-Hierarchie
Zwei eng abgegrenzte Fokus-Dimensionen. (A) Dezimaltrennzeichen: Grep-Suche `[0-9]\.[0-9]` über das gesamte Dokument (40 Treffer), einzeln klassifiziert — ausschließlich Abschnittsverweise ("Abschnitt~4.1"), Datumsangaben ("24.07.2026", deutsches Format korrekt), LaTeX-Technikparameter ("margin=2.5cm", `\includegraphics[width=0.6\textwidth]`) und arXiv-IDs ("arXiv:2004.00980"). Alle tatsächlichen Zahlenwerte im Fließtext ($B = 15{,}7576$, Politik-Score $26{,}00$) verwenden bereits durchgängig die korrekte deutsche `{,}`-Schreibweise in Math-Mode — kein einziger englischer Dezimalpunkt bei einem echten Zahlenwert gefunden. Das einzige `verbatim`-Environment im Dokument (ASCII-Architekturdiagramm, Abschnitt 3.3) enthält keine Zahlen. (B) Überschriften-Hierarchie: Vollständige Extraktion aller 24 `\section`/`\subsection`-Befehle — durchgängig zweistufige Struktur, kein einziger Ebenensprung (`\subsubsection` wird im gesamten Dokument nicht verwendet, daher auch keine Auslassung möglich), einheitliche deutsche Substantivgroßschreibung ohne Mischung von Titelcase- und Satzanfangskonvention. Ehrliches Ergebnis: 0 neue Funde, keine Textänderungen. Details: [[15_Findings_Runde15]].

## Runde 14 — Fußnoten-Vollständigkeit/Reihenfolge & Synonym-Konsistenz von Fachbegriffen
Zwei Teil-Fokusse: (1) Fußnoten — das Dokument enthält keine einzige `\footnote{}`-Anweisung (alle Referenzen laufen über Autor-Jahr-Zitation/`thebibliography`), damit strukturell 0 Funde für diese Dimension. (2) Synonym-Konsistenz von Fachbegriffen — drei neue Funde: `TUNER_ENV_LOW` war an seiner Definitionsstelle (Z.769) noch als "Umweltqualität" statt "Umweltbelastung" beschrieben (dasselbe Muster wie der Runde-12-Fix, hier eine übersehene weitere Stelle) — gefixt; "Stabilitätswerte" (Z.797) als einmaliges, sonst im Dokument nicht vorkommendes Synonym für "Balance-Score" im selben Aufzählungspunkt — gefixt; uneinheitliche Seed-Schreibweise ("Trainings-Seed" vs. "Trainingsseeds" vs. "Zufallsseeds") dokumentiert, aber nicht gefixt (reine Orthographie, >5 verteilte Stellen, niedrige Priorität analog R5-#8). Zusätzlich als Nachtrag aus Runde 12/13 (zählt nicht als neuer Rundenfund) die bereits bekannte, aber außerhalb des Runde-13-Fokus liegen gelassene "Umweltqualität"-Stelle in der Synthese-Subsection (Z.849) gefixt. Geprüfte, unauffällige Begriffsfelder ohne Fund: Agent/System/Modell (kontextuell disambiguiert), Simulation/Spiel/Umgebung/Environment (konsistent nach Sutton & Barto bzw. Vester getrennt verwendet), Politik-Score/Politik-Wert (bereits seit Runde 1 als TODO dokumentiert, kein neuer Fund). Details: [[14_Findings_Runde14]].

## Runde 13 — Konsistenz Zusammenfassung/Abstract/Einleitung vs. Hauptteil
Gezielter Fokus, ob Abstract/Einleitung Ergebnisse, Methoden, Zahlen oder Forschungsfragen behaupten, die im Hauptteil abweichend, widersprüchlich oder gar nicht auftauchen, sowie ein Kapitel-für-Kapitel-Abgleich der in der Einleitung angekündigten Struktur. Abstract-Kennzahlen (100\,% Überlebensrate bei $B\approx10{,}61$, Peak-Optimum $B=15{,}7576$ bei fünf von sechs Seeds) stimmen exakt mit Tabelle~tab:seeds und Abschnitt 4.2 überein. Alle vier Forschungsleitfragen werden in der Synthese-Subsection (Abschnitt 4.5) explizit einzeln aufgegriffen (RQ1-3 in Kapitel 4, RQ4 ausdrücklich auf Kapitel 5 verwiesen und dort auch tatsächlich behandelt). Die Kapitel-Struktur-Ankündigung der Einleitung stimmt mit den tatsächlichen Abschnittsüberschriften und -inhalten überein, inkl. der in Kapitel 5 tatsächlich vorhandenen ethischen Diskussion. "Acht vernetzte Lebensbereiche" (Einleitung) stimmt mit dem Zustandsraum $\mathcal{S}\in\mathbb{R}^8$ überein. Der in der Einleitung angekündigte, aber im Hauptteil nicht als eigenständige Ergebnisse gezeigte PPO/MCTS-Baseline-Vergleich wurde geprüft, ist aber deckungsgleich mit dem bereits dokumentierten Themenstellungs-Framing-Team-Entscheidungspunkt — kein neuer Fund. Ehrliches Ergebnis: 0 neue Funde, keine Textänderungen. Details: [[13_Findings_Runde13]].

## Runde 12 — Diagramm-/Abbildungs-Achsenbeschriftungen & Legenden-Text vs. Fließtext
Enger Unterfokus, erstmals mit visuellem Zugriff auf die tatsächlichen datengetriebenen Plot-Bilder (`Final_Sovereign_Champion/evo13_balance_curves.png`, `oekolopoly_trajectory_subplots.png`, `oekolopoly_action_allocation.png`, `oekolopoly_phase_space.png` — Runde 8 hatte nur die Caption-Texte selbst geprüft, ohne die Bilder zu öffnen). Vier neue Funde, alle in Captions/Fließtext gefixt: (1) `fig:balance`-Caption beschrieb nur das obere Panel (Balance-Score), das untere Panel (überlebte Runden $r$, eigene Referenzlinie "Ziel: Runde 30") blieb unerwähnt — Caption ergänzt. (2) `fig:subplots`-Caption nannte pro Panel nur eine Variable, tatsächlich zeigt jede Panel-Legende 2-3 Variablen — Caption an die tatsächlichen Legenden angeglichen. (3) Fließtext nannte Subplot B "Umweltqualität", während Legende/Caption/`fig:phase` durchgängig "Umweltbelastung" verwenden (semantisch gegensätzlich gepolte Begriffe) — vereinheitlicht. (4) `fig:allocation`-Caption erwähnte nicht die laut Legende über den gesamten Spielverlauf dominante Produktions-Allokation — ergänzt. Ein fünfter, verwandter Fund (Seed 17 fehlt in der Legende von `evo13_balance_curves.png`, obwohl Fließtext und Tabelle~tab:seeds sechs Seeds nennen) wurde bewusst nicht blind gefixt, da eine Bilddatei betroffen ist — siehe [[OFFENE_PUNKTE]] R12-#5. Details: [[12_Findings_Runde12]].

## Runde 11 — Sprachstil/Wortwahl/Lesbarkeit
Gezielter Fokus auf Sprachstil: unklare Formulierungen, Anglizismen ohne Not, Passiv-Häufung, zu lange Schachtelsätze, Füllwörter, uneinheitliches Register zwischen Kapiteln, missverständliche Formulierungen. Grep-Suche nach klassischen Füllwörtern ("eigentlich", "im Grunde", "quasi" etc.) ergab keinen einzigen Treffer im gesamten Dokument. Gefundene Anglizismen (Reward, State, Environment, Wrapper, Checkpoint etc.) sind etablierte RL-Fachterminologie, keine vermeidbare Anglizismen. Passivkonstruktionen liegen im für die Textsorte üblichen Rahmen, keine Ballung identifiziert. Geprüfte Schachtelsätze (u.a. Z.104-109, Z.325-328, Z.507-512) sind grammatisch korrekt und eindeutig. Ein Kandidat (Guardian-Beschreibung Z.583-587) wurde als stilistisch dicht, aber nicht risikoarm genug für einen Blind-Edit eingestuft und auch nicht als hartes Missverständnis dokumentiert. Registerabweichungen in Abschnitt 5/Kapitel 6 wurden bewusst nicht gezählt, da diese Abschnitte laut TODO-Kommentaren ohnehin vor Abgabe von der Gruppe umformuliert werden. Ehrliches Ergebnis: 0 neue Funde, keine Textänderungen. Details: [[11_Findings_Runde11]].

## Runde 10 — Redundanzen/Wiederholungen
Gezielter Fokus auf Redundanzen: Sätze/Aussagen/Erklärungen, die an mehreren Stellen fast wortgleich wiederholt werden ohne Mehrwert, sowie widersprüchliche Wiederholungen derselben Aussage mit leicht anderer Formulierung. Zwei neue Funde: (1) Die Zeitangabe "Jahr 10 bis 12" für den menschlichen Systemkollaps wird im selben Absatz (Abschnitt 2.2) zweimal fast wortgleich genannt, die zweite Nennung liefert keine neue Information -- gekürzt zu "Ab diesem Schwellenwert". (2) Zwei direkt aufeinanderfolgende Absätze in Abschnitt 5 erklären das Ashby'sche Gesetz der erforderlichen Varietät nahezu identisch (Kernaussage: Modellkomplexität erfordert entsprechend hohe Agentenkomplexität) -- der zweite Absatz wurde auf einen Kurzverweis reduziert, sein einziger neuer Inhaltssatz blieb erhalten. N6 (Success-Paradox-Redundanz Einleitung/2.2) wurde wie in der Aufgabenstellung vorgegeben nicht erneut als neuer Fund gezählt, da bereits seit Runde 3 dokumentiert. Details: [[10_Findings_Runde10]].

## Runde 9 — Formeln/mathematische Notation
Gezielter Fokus auf mathematische Notation: Symbol-/Variablenkonsistenz, Kollisionen, Indexkonsistenz, Operator-/Klammerungsnotation, Einheiten in Formeln, Formel-Nummerierung/`\eqref`-Konsistenz. Zwei neue Funde: (1) Die Transitionsfunktion in Abschnitt 3.1 schrieb die Zustandsinstanz kalligrafisch als $\mathcal{S}_t$, obwohl der Text $\mathcal{S}$ explizit nur für den Zustandsraum reserviert und im Rest des Dokuments (Abschnitt 3.3) konsequent die kleingeschriebene Notation $s$ für Zustandsinstanzen nutzt — an die restliche Konvention angeglichen ($s_t$). (2) Die Rundenzahl wird einmal als $r$ (Vester-Balance-Formel) und einmal als $t$ (Marathon-Bonus-Indikator, MDP-Zeitschritt) notiert, ohne dass der Zusammenhang erklärt wird — erklärender Halbsatz ergänzt, analog zur $p$/$D$-Klärung aus Runde 4. Formel-Nummerierung ist durchgängig konsistent (keine `\begin{equation}`/`\eqref` im gesamten Dokument, alle drei Formeln unnummeriert) — kein Fund, da kein Einzelfall abweicht. Details: [[09_Findings_Runde9]].

## Runde 8 — Abbildungen/Diagramme/Captions/Tabellen-Formatierung
Gezielter Fokus auf Abbildungen/Diagramme/Captions/Tabellen: Achsenbeschriftungen laut Fließtext-Beschreibung, Caption-Vollständigkeit, Tabellen-Spaltenköpfe vs. Fließtext-Terminologie, Label/Ref-Konsistenz, Bildpfad-Konsistenz. Ein neuer, klar behebbarer Fund: Tabelle~tab:sweep nannte die drei Sensitivitäts-Parameter in den Spaltenköpfen ohne das vom Fließtext durchgängig verwendete `TUNER_`-Präfix — Spaltenköpfe entsprechend korrigiert. Bildpfad-Inkonsistenz (N5), knappe Captions (N4) und Ø-Symbol-Frage (R5-#9) bleiben unverändert gültig, keine neuen Funde dort. Details: [[08_Findings_Runde8]].

## Runde 7 — Zahlen-/Statistik-Konsistenz
Gezielter Fokus auf genau die Dimension, die Runde 3 und 5 bereits teilweise abgedeckt hatten: Übereinstimmung von Fließtext-Zahlen mit Tabellen/Diagrammen, Konsistenz von Mittelwerten/Standardabweichungen/Prozentangaben über mehrere Erwähnungen derselben Metrik, Rundungsfehler, Einheiten. Alle Kernkennzahlen ($B_{\max}=15{,}7576$, Seed-Tabelle, Sweep-Tabelle mit $N=31$, Politik-Score 26,00, 847 Aktionskombinationen, 100%-Überlebensrate, 83%-Seed-Konvergenz) wurden per Grep-Querschnitt über das gesamte Dokument gegenübergestellt — keine Abweichung, kein Rundungsfehler gefunden. Ehrliches Ergebnis: 0 neue Funde, keine Textänderungen. Details: [[07_Findings_Runde7]].

## Runde 6 — Zitate/Referenzen, Kapitel-Übergänge, Argumentationslogik
Fokus auf drei bisher weniger systematisch geprüfte Kategorien. Entscheidender Unterschied zu Runde 3 (die zwei Literaturangaben als "unverifiziert" markiert hatte): diesmal stand Internetzugriff zur Verfügung, wodurch beide Verdachtsfälle bestätigt und korrigiert werden konnten — Alshiekh et al. (2018) hatte zwei falsch zugeschriebene Autoren (Mukadam/Yentürk statt Bloem/Ehlers/Könighofer), Kanervisto et al. (2020) hatte zusätzlich zum bereits vermuteten falschen dritten Autor auch einen falschen Titel und eine arXiv-ID, die zu einem komplett anderen Paper gehört. Dazu ein Argumentationslogik-Fund: eine Formulierung in Abschnitt 4.2 ("unvorhergesehene Systemereignisse") widersprach der unmittelbar vorangehenden Klarstellung zur Stochastik-Quelle. Kapitel-Übergänge lieferten keine neuen Funde über die bereits dokumentierten N7/O7/O8 hinaus. Details: [[06_Findings_Runde6]].

## Runde 5 — Formalia-Nachlese (bisher unsystematisch geprüfte Kategorien)
Fokus auf Kategorien, die Runde 1-4 nicht gezielt abgesucht hatten: Kapitel-Nummerierung/Terminologie ("Kapitel 4.X" vs. "Abschnitt 4.X", 8 Stellen gefixt), Anführungszeichen-Stil (gerade statt deutsche „…"-Zeichen), Zahlen-/Prozent-Notation, fehlende Abkürzungsdefinition (DRL), Fett/Kursiv-Konsistenz (Smog-Schild bei Ersteinführung). 5 offen gelassene Punkte sind Stil-/Methodenfragen ohne eindeutigen Fehler (Kommastellen-Präzision zwischen zwei Tabellen, fehlendes Abkürzungsverzeichnis, geschütztes Leerzeichen `~` uneinheitlich, Ø-Symbol vs. ausgeschriebener Durchschnitt, Terminologie-Drift "31 Umgebungen/Störszenarien/N=31"). Details: [[05_Findings_Runde5]].

⚠️ Zusätzlich existiert eine ältere, separate Review-Struktur mit **67 unabhängigen Rohbefunden** vom Antigravity-Agent (Hub: [Oekolopoly_Hausarbeit_Review_Hub.md](file:///G:/Meine%20Ablage/Antigravity/Oekolopoly_Hausarbeit_Review_Hub.md)) — nicht in obiger Zählung, überschneidet sich stark mit Runde 1-3. Siehe [[03_Findings_Runde3]] Abschnitt "Hinweis".

## Wiederkehrende Muster (über alle Runden)
Diese Muster tauchten mehrfach auf — nützlich, um Runde 3+ Funde schnell einzuordnen:
1. **Unbelegte Kausalattribution:** Effekt beobachtet, aber einer einzelnen Ursache/Schicht zugeschrieben ohne isolierten Test (MCTS-Pruning, Black-Sky-Shield, "außerordentliche Konvergenz")
2. **Als Fakt behauptet, was eigentlich offene Ablation/Zukunftsarbeit ist** (Ablationsstudie, Robustheits-Overclaim aus n=1)
3. **Symbol-/Begriffs-Kollisionen** zwischen Abschnitten (S/A/D, Ashby dt/engl, "Burn"-Naming)
4. **Abstract/Einleitung überzeichnet, was der Ergebnisteil tatsächlich zeigt** (Plural "Paradoxien", verschmolzene Checkpoints, angekündigte-aber-nie-gezeigte Baselines wie DQN/Heuristiken)
5. **Gleiche Quelle, unterschiedliche Präzision an zwei Stellen zitiert** (Spieljahr 12 vs. 10-12)

→ Bei Runde 3+: prüfen ob neue Funde in eines dieser 5 Muster fallen, das hilft bei der Priorisierung ("sinnvoll zu fixen" vs. Erbsenzählerei).

## Was NICHT automatisch gefixt wird (Team-Entscheidung nötig)
Siehe [[00_Index]] Abschnitt "Offene Punkte" — Matrikelnummern, Eidesstattliche Versicherung, Themenstellungs-Framing, Fazit/5.5-Umformulierung, Google-Drive-Kommentar-Migration.
