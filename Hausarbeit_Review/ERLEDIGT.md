---
project: Oekolopoly
subproject: Hausarbeit_Review
status: active
last_updated: 2026-07-20
---

# Erledigt — kompakte Übersicht aller Fixes

← zurück zu [[00_Index]]

Kompakte Zusammenfassung. Volltext-Details je Runde: [[01_Findings_Runde1]] · [[02_Findings_Runde2]] · [[03_Findings_Runde3]]

## Runde 15 — Dezimaltrennzeichen-Konsistenz & Kapitel-/Abschnitts-Überschriften-Hierarchie (0 von 0 gefixt)
Systematischer Grep-Durchgang über alle `\d.\d`-Zahlenmuster im Dokument (40 Treffer) — ausschließlich unproblematische Kategorien (Abschnittsverweise "Abschnitt~4.1", Datumsangaben "24.07.2026", LaTeX-Technikparameter "margin=2.5cm", arXiv-IDs). Alle Zahlenwerte im Fließtext nutzen bereits konsequent die deutsche `{,}`-Schreibweise ($B = 15{,}7576$, $26{,}00$). Vollständige Gliederungsextraktion (24 Überschriften) zeigt keinen Nummerierungs-Ebenensprung (`\subsubsection` wird im gesamten Dokument nicht verwendet) und keine gemischte Groß-/Kleinschreibungs-Konvention. Ehrliches Nullergebnis, keine Textänderungen nötig. Details: [[15_Findings_Runde15]].

## Runde 1 — 6-Dimensionen-Workflow (14 von 26 gefixt)
Symbolkollisionen ($S$, $A$, $D$), Seed-Widerspruch ("jeder" → "Mehrzahl"), überzogene Kausalsprache ("garantiert", "zwingend erforderlich"), Zitat-Korrektur (MCTS-Grundlage: Silver → Browne 2012), Architektur-/MCTS-Diagramm an Text angeglichen, "Burn"-Naming vereinheitlicht, "statistische Signifikanz" → "deskriptive Konsistenz", Robustheits-Overclaim qualifiziert, Kapitel-Referenzfehler im Fazit korrigiert, Ashby dt./engl. vereinheitlicht, Vester (2002) referenziert, "Innovatives Reward Shaping" neutralisiert.

## Runde 2 — Aussagen/Kausalität-Fokus (18 von 19 gefixt)
Stochastik-Widerspruch (RQ2 vs. deterministisches Regelwerk) klargestellt, Ablationsstudie als unbelegte Erwartung statt Fakt markiert, RQ4/Kapitel-5-Lücke (mechatronische Systeme) geschlossen, Abstract-Checkpoint-Verschmelzung getrennt, unbelegte Baseline-Kausalbehauptungen (menschlich, Heuristik, DQN) korrigiert/entfernt, Sensitivitäts-Plateau als Zufallsbefund markiert, MCTS-Pruning- und Black-Sky-Shield-Attribution als unbelegt markiert, Grammatikfehler Z.507 repariert, "außerordentliche Konvergenz" abgeschwächt, 847-vs-10⁹-Aktionsraum erklärt (Aktionsmaskierung ergänzt), Einzelschicht-Zuschreibung auf Zusammenspiel umformuliert, Plural "Paradoxien" → Singular, Spieljahr-Präzision vereinheitlicht ("10 bis 12"), RL-vs-Mensch-Überlebensdauer-Darstellung korrigiert. Zusätzlich: 5 fehlende Abbildungen im Word-Dokument nachträglich eingebettet.

## Runde 3 — Übersehene Kapitel & Konsistenz (2 von 13 gefixt)
4× Kapitelverweis "5.5" → "Abschnitt 5.1" korrigiert, "Rundenhorizont von 30 Jahren" → "Runden" vereinheitlicht. (Die übrigen 11 Funde bewusst nicht blind gefixt — teils unverifizierte Literaturangaben, teils niedrige Priorität; siehe [[03_Findings_Runde3]] und [[OFFENE_PUNKTE]].)

## Runde 4 — Vollständiger Re-Read & Konsistenz-Nachlese (6 von 9 gefixt)
Englisches Stehenbleibsel "The MCTS ist..." korrigiert, Symbolkollision $S$ vs. $\mathcal{S}$ im Zustandsraum (Abschnitt 2.4) an 3.1 angeglichen, klärender TODO-Kommentar zum Politik-Score 26,00 (übersteigt definierten Wertebereich) ergänzt, zwei weitere übersehene "Jahr" statt "Runden"-Stellen (Caption Abbildung Aktionsallokation, Fazit) korrigiert, Symbol-Diskrepanz Politik-Wert $p$ vs. Zustandsvariable $D$ durch Halbsatz geklärt. (Die übrigen 3 Funde bewusst nicht blind gefixt — Terminologie-Entscheidungen bzw. Dateninterpretation; siehe [[04_Findings_Runde4]] und [[OFFENE_PUNKTE]].)

## Runde 5 — Formalia-Nachlese (5 von 10 gefixt)
"Kapitel 4.X" → "Abschnitt 4.X" für Unterabschnitts-Verweise an 8 Stellen vereinheitlicht (inkl. geschütztem Leerzeichen), gerade Anführungszeichen bei "Störungsresilienz" auf deutsche Typografie „…" korrigiert, Prozent-Notation "$100\%$" auf "100\,\%" vereinheitlicht, Abkürzung "DRL" bei Ersteinführung ausgeschrieben, "Smog-Schild" bei erster Nennung analog zu späteren Stellen mit `\emph{}` ausgezeichnet. (Die übrigen 5 Funde bewusst nicht blind gefixt — Stil-/Methodenfragen ohne eindeutigen Fehler; siehe [[05_Findings_Runde5]] und [[OFFENE_PUNKTE]].)

## Runde 6 — Zitate/Referenzen, Kapitel-Übergänge, Argumentationslogik (3 von 3 gefixt)
Alshiekh et al. (2018)-Autorenliste per Web-Recherche korrigiert (Bloem/Ehlers/Könighofer statt Mukadam/Yentürk, Seitenangabe ergänzt), Kanervisto et al. (2020)-Zitat komplett berichtigt (Titel "Action Space Shaping in Deep Reinforcement Learning" statt "Action Masking in Reinforcement Learning", dritter Autor Hautamäki statt Schraner, arXiv-ID 2004.00980 statt der zu einem anderen Paper gehörenden 2006.14171), widersprüchliche Formulierung "unvorhergesehene Systemereignisse" in Abschnitt 4.2 an die deterministische Spielregelwerk-Klarstellung im selben Abschnitt angeglichen. Löst die beiden seit Runde 3 offenen "Literaturangaben unverifiziert"-Punkte auf.

## Runde 7 — Zahlen-/Statistik-Konsistenz-Fokus (0 von 0 gefixt)
Gezielte Prüfung aller im Dokument wiederholt genannten Kennzahlen (Balance-Optimum, Seed-Tabelle, Sweep-Tabelle, Prozentangaben, Politik-Score, Aktionsraumgröße) gegen Fließtext und Diagramme — keine neue Inkonsistenz gefunden, keine Textänderungen nötig. Details: [[07_Findings_Runde7]].

## Runde 8 — Abbildungen/Diagramme/Captions/Tabellen-Formatierung-Fokus (1 von 1 gefixt)
Sweep-Tabelle (Tabelle~tab:sweep) nannte die Sensitivitäts-Parameter in den Spaltenköpfen ohne das `TUNER_`-Präfix, das der Fließtext bei jeder Nennung mitführt (`TUNER_QOL_TARGET`, `TUNER_ENV_LOW`, `TUNER_MCTS_POL_LIMIT`) — Spaltenköpfe an Fließtext-Terminologie angeglichen, `\small` ergänzt, um die längeren Köpfe ohne Overfull-hbox unterzubringen. Details: [[08_Findings_Runde8]].

## Runde 9 — Formeln/mathematische Notation-Fokus (2 von 2 gefixt)
Zustandsinstanz-Notation $\mathcal{S}_t$ (Transitionsfunktion Abschnitt 3.1) an die im Rest des Dokuments (Abschnitt 3.3: $\pi_\theta(a|s)$, $V_\phi(s)$, $R(s,a)$) verwendete kleingeschriebene Standardnotation $s_t$ angeglichen — die kalligrafische Schreibweise $\mathcal{S}$ war laut Text explizit dem Zustandsraum vorbehalten, wurde hier aber versehentlich auch für die Zustandsinstanz verwendet. Erklärender Halbsatz ergänzt, der den MDP-Zeitschritt $t$ (Marathon-Bonus-Formel, $\mathbb{I}(t=30)$) mit der in derselben Formelgruppe eingeführten finalen Rundenzahl $r$ (Vester-Balance-Formel) verknüpft, analog zur bereits in Runde 4 vorgenommenen $p$/$D$-Klärung. Details: [[09_Findings_Runde9]].

## Runde 14 — Fußnoten-Vollständigkeit/Reihenfolge & Synonym-Konsistenz-Fokus (3 von 3 gefixt, +1 Nachtrag)
Fußnoten-Dimension strukturell gegenstandslos: Dokument nutzt an keiner Stelle `\footnote{}`, alle Referenzen laufen über Autor-Jahr-Zitation — 0 Funde. Synonym-Konsistenz: `TUNER_ENV_LOW` war an seiner Definitionsstelle (Sensitivitätsanalyse) noch als "Umweltqualität" statt konsistent "Umweltbelastung" beschrieben — korrigiert. "Stabilitätswerte" als einmaliges Synonym für "Balance-Score" im selben Aufzählungspunkt zu "Balance-Score" vereinheitlicht. Uneinheitliche Seed-Schreibweise ("Trainings-Seed"/"Trainingsseeds"/"Zufallsseeds") dokumentiert, nicht gefixt (reine Orthographie, zu viele Stellen). Zusätzlich als Nachtrag aus Runde 12/13 die bekannte "Umweltqualität"-Stelle in der Synthese-Subsection (Abschnitt 4.5) auf "Umweltbelastung" korrigiert — zählt nicht als neuer Rundenfund. Details: [[14_Findings_Runde14]].

## Runde 13 — Konsistenz Zusammenfassung/Abstract/Einleitung vs. Hauptteil-Fokus (0 von 0 gefixt)
Gezielte Prüfung, ob Abstract/Einleitung Ergebnisse, Zahlen oder Forschungsfragen behaupten, die im Hauptteil abweichend oder unbehandelt bleiben: Abstract-Kennzahlen (100\,% Überlebensrate bei $B\approx10{,}61$, Peak-Optimum $B=15{,}7576$ bei fünf von sechs Seeds), alle vier Forschungsleitfragen (per Synthese-Subsection Abschnitt 4.5 explizit auf Kapitel 4/5 zurückbezogen), die Kapitel-Struktur-Ankündigung sowie die "acht Lebensbereiche"-Angabe wurden gegen den Hauptteil abgeglichen — keine Abweichung gefunden. Der angekündigte, aber im Hauptteil nicht als eigenständige Ergebnisse gezeigte "PPO/MCTS-Baseline-Vergleich" ist keine neue Inkonsistenz, sondern deckungsgleich mit dem bereits dokumentierten Themenstellungs-Framing-Punkt. Details: [[13_Findings_Runde13]].

## Runde 12 — Diagramm-/Abbildungs-Achsenbeschriftungen & Legenden-Text vs. Fließtext-Fokus (4 von 4 gefixt)
Erstmals visuelle Prüfung der tatsächlichen Plot-Bilder (`Final_Sovereign_Champion/*.png`, nicht `docs/images/`): `fig:balance`-Caption um die Beschreibung des bisher unerwähnten zweiten Panels (überlebte Runden $r$, Referenzlinie "Ziel: Runde 30") ergänzt, `fig:subplots`-Caption von "je eine Variable pro Panel" auf die tatsächlichen Mehr-Variablen-Legenden je Panel korrigiert (A: Sanierung/Aufklärung/Lebensqualität, B: Produktion/Umweltbelastung/Politik, C: Bevölkerung/Vermehrungsrate), Begriffs-Inkonsistenz "Umweltqualität" (Fließtext) vs. "Umweltbelastung" (Legende/Caption/`fig:phase`) vereinheitlicht, `fig:allocation`-Caption um die zuvor unerwähnte, tatsächlich dominante Produktions-Allokation ergänzt. Ein verwandter Fund (Seed 17 fehlt in der Diagramm-Legende, obwohl in Tabelle/Fließtext gelistet) bewusst nicht blind gefixt, da Bilddatei betroffen — siehe [[OFFENE_PUNKTE]] R12-#5. Details: [[12_Findings_Runde12]].

## Runde 11 — Sprachstil/Wortwahl/Lesbarkeit-Fokus (0 von 0 gefixt)
Gezielte Prüfung auf unklare Formulierungen, Anglizismen ohne Not, Passiv-Häufung, Schachtelsätze, Füllwörter und uneinheitliches Register zwischen Kapiteln — keine neue Inkonsistenz gefunden, keine Textänderungen nötig. Grep-Suche nach klassischen Füllwörtern ergab keinen einzigen Treffer im gesamten Dokument; gefundene Anglizismen sind etablierte, fachlich notwendige RL-Terminologie. Details: [[11_Findings_Runde11]].

## Runde 10 — Redundanzen/Wiederholungen-Fokus (2 von 2 gefixt)
"Jahr 10 bis 12"-Zeitangabe, die im selben Absatz (Abschnitt 2.2, menschliche Baseline) zweimal fast wortgleich genannt wurde, auf eine Nennung gekürzt (zweite Stelle: "Ab diesem Schwellenwert" statt erneuter Zeitangabe). Zwei aufeinanderfolgende Absätze in Abschnitt 5, die das Ashby'sche Gesetz der erforderlichen Varietät nahezu identisch erklärten, zusammengeführt: zweiter Absatz auf einen Kurzverweis reduziert, neuer Inhalt (Unklarheit über den Grad der Modellkomplexität) vollständig erhalten. Details: [[10_Findings_Runde10]].

## Alter 67-Befund-Hub — Abgleich abgeschlossen
Beim Abgleich gegen den aktuellen `hausarbeit.tex`-Stand bestätigt: M1, M2, O2, O4/M4 (Vester), M5 (Browne), M3 (NMCTS-Begriff nicht mehr vorhanden), N1 (vier Forschungsleitfragen korrekt), N3 (alle Labels referenziert), O5 waren bereits durch Runde 1-3 abgedeckt oder sind gegenstandslos. Details siehe [[OFFENE_PUNKTE]] Abschnitt "Geprüft und als bereits erledigt eingestuft". Rohdaten-Archiv, nicht mehr aktiv gepflegt: [Hub](file:///G:/Meine%20Ablage/Antigravity/Oekolopoly_Hausarbeit_Review_Hub.md), [68 Einzelnotizen](file:///G:/Meine%20Ablage/Antigravity/Oekolopoly_Project/docs/obsidian_hausarbeit/).

## Fixes aus Runde 16 (Hervorhebungen von Fachbegriffen)
Details siehe [[16_Findings_Runde16]].

| Fund | Kurzbeschreibung | Status | Kategorie | Maßnahme |
|---|---|---|---|---|
| 1 | `Marathon-Bonus` bei erster Nennung (Z. 80) nicht hervorgehoben | ✅ Fixed | Formatierungskonsistenz | Z. 80 um `\emph{}` ergänzt |
| 2 | `Guardian` bei erster Nennung (Z. 83) nicht hervorgehoben | ✅ Fixed | Formatierungskonsistenz | Z. 83 um `\emph{}` ergänzt |
| 3 | `Sovereign Guardian` bei erster Nennung (Z. 173) nicht hervorgehoben | ✅ Fixed | Formatierungskonsistenz | Z. 173 um `\emph{}` ergänzt |
| 4 | `Sovereign Guardian` in späteren Nennungen mit `\emph{}` | ✅ Fixed | Formatierungskonsistenz | Überflüssige `\emph{}` aus Z. 435, 453, 764 entfernt |
| 5 | `Guardian` in späterer Nennung (Z. 585) mit `\emph{}` | ✅ Fixed | Formatierungskonsistenz | Z. 585 bereinigt |
| 6 | `Success Paradox` in späterer Nennung (Z. 233) mit `\emph{}` | ✅ Fixed | Formatierungskonsistenz | Z. 233 bereinigt |
| 7 | `Smog-Schild` in späteren Nennungen mit `\emph{}` | ✅ Fixed | Formatierungskonsistenz | Überflüssige `\emph{}` aus Z. 929, 1096 entfernt |

## Gesamtzahl (dedupliziert, ohne Doppelzählung)
- **74** Fixes aus Runde 1-16 (Runde 16 brachte 10 Formatierungsfixes)
- **22** bewusst offen gelassen (Runde 1-6 + R12-#5 + R14-#3, teils Team-Aufgabe, teils Stilfrage; die beiden Verifikations-Vorbehalte aus Runde 3 wurden in Runde 6 aufgelöst)
- **2** verworfen (Runde 1, Verify-Pass)
- **67 Hub-Rohbefunde:** vollständig gegen obige Fixes abgeglichen, keine zusätzlichen Fixes nötig — 5 wirklich neue kosmetische Punkte identifiziert (siehe [[OFFENE_PUNKTE]])
