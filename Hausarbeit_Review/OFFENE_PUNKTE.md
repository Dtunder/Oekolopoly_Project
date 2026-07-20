---
project: Oekolopoly
subproject: Hausarbeit_Review
status: active
last_updated: 2026-07-20
---

*Runde 16 ([[16_Findings_Runde16]]) hat 10 Abweichungen bei der Hervorhebung von Fachbegriffen identifiziert und alle direkt gefixt, um durchgängig die "First Mention Only"-Regel anzuwenden. Keine neuen offenen Punkte aus Runde 16.*

*Runde 15 ([[15_Findings_Runde15]]) hat 0 neue Punkte identifiziert (Dezimaltrennzeichen-Konsistenz & Kapitel-/Abschnitts-Überschriften-Hierarchie) — alle Zahlenwerte im Fließtext nutzen bereits die korrekte deutsche `{,}`-Schreibweise, alle `\d.\d`-Grep-Treffer sind Abschnittsverweise/Daten/Technikparameter; die Gliederung (24 Überschriften) hat keinen Ebenensprung und keine gemischte Groß-/Kleinschreibungs-Konvention. Keine neuen offenen Punkte aus Runde 15.*

*Runde 14 ([[14_Findings_Runde14]]) hat 3 neue Punkte identifiziert (Fußnoten-Vollständigkeit/Reihenfolge & Synonym-Konsistenz von Fachbegriffen), 2 davon direkt gefixt: `TUNER_ENV_LOW`-Definition "Umweltqualität" → "Umweltbelastung" (weitere übersehene Stelle desselben Runde-12-Musters), "Stabilitätswerte" → "Balance-Score" (einmaliges Synonym im selben Satzblock). Die Fußnoten-Dimension ergab strukturell 0 Funde, da das Dokument keine `\footnote{}`-Anweisungen enthält. Ein Punkt (uneinheitliche Seed-Schreibweise "Trainings-Seed"/"Trainingsseeds"/"Zufallsseeds") ist unten als R14-#3 in der Kosmetisch-Liste ergänzt. Zusätzlich wurde als Nachtrag aus Runde 12/13 die bekannte "Umweltqualität"-Stelle in der Synthese-Subsection (Abschnitt 4.5) gefixt — zählt nicht als neuer Rundenfund.*

*Runde 13 ([[13_Findings_Runde13]]) hat 0 neue Punkte identifiziert
(Konsistenz Zusammenfassung/Abstract/Einleitung vs. Hauptteil) —
Abstract-Kennzahlen, alle vier Forschungsleitfragen (per Synthese-
Subsection Abschnitt 4.5 explizit auf Kapitel 4/5 zurückbezogen), die
Kapitel-Struktur-Ankündigung und die "acht Lebensbereiche"-Angabe wurden
gezielt gegen den Hauptteil geprüft, keine Abweichung gefunden. Der in
der Einleitung angekündigte PPO/MCTS-Baseline-Vergleich, der im
Hauptteil nicht als eigenständige Ergebnisse erscheint, ist deckungsgleich
mit dem bereits unten dokumentierten "Themenstellungs-Framing"-Punkt und
wurde bewusst nicht erneut gezählt. Keine neuen offenen Punkte aus
Runde 13.*

*Runde 12 ([[12_Findings_Runde12]]) hat 4 neue Punkte identifiziert (Achsenbeschriftungen/Legenden-Text vs. Fließtext, mit visueller Prüfung der tatsächlichen Plot-Bilder unter `Final_Sovereign_Champion/`) und 3 davon direkt gefixt: unvollständige `fig:balance`-Caption (fehlende Beschreibung des zweiten Panels/der zweiten y-Achse "Runden r") ergänzt, `fig:subplots`-Caption an die tatsächlichen Mehr-Variablen-Legenden je Panel angeglichen, "Umweltqualität" im Fließtext zu "Umweltbelastung" korrigiert (Konsistenz mit Legende/Caption/`fig:phase`). Zusätzlich Caption von `fig:allocation` um die dominante, bisher unerwähnte Produktions-Allokation ergänzt. Ein weiterer, eng verwandter Fund (Seed 17 fehlt in der Legende von `evo13_balance_curves.png`, obwohl in Tabelle~tab:seeds und Fließtext gelistet) ist unten in der Kosmetisch-Liste als R12-#5 ergänzt, da eine Bilddatei betroffen ist und daher Team-Entscheidung nötig ist.*

*Runde 11 ([[11_Findings_Runde11]]) hat 0 neue Punkte identifiziert (Sprachstil/Wortwahl/Lesbarkeit) — unklare Formulierungen, Anglizismen ohne Not, Passiv-Häufung, Schachtelsätze, Füllwörter und Registerabweichungen zwischen Kapiteln wurden gezielt geprüft, keine neue Inkonsistenz gefunden. Ein Kandidat (Guardian-Beschreibung Z.583-587) wurde als stilistisch dicht, aber nicht risikoarm genug für einen Blind-Edit eingestuft und bewusst nicht als offener Punkt dokumentiert, da kein hartes Missverständnis vorliegt. Keine neuen offenen Punkte aus Runde 11.*

*Runde 10 ([[10_Findings_Runde10]]) hat 2 weitere Punkte identifiziert (Redundanzen/Wiederholungen) und beide direkt gefixt: doppelte "Jahr 10 bis 12"-Zeitangabe im selben Absatz (Abschnitt 2.2) gekürzt, wortgleiche Doppel-Erklärung des Ashby'schen Gesetzes in zwei aufeinanderfolgenden Absätzen (Abschnitt 5) auf Kurzverweis reduziert. Keine neuen offenen Punkte aus Runde 10.*

*Runde 9 ([[09_Findings_Runde9]]) hat 2 weitere Punkte identifiziert (Formeln/mathematische Notation) und beide direkt gefixt: Zustandsinstanz-Notation $\mathcal{S}_t$→$s_t$ vereinheitlicht, erklärender Halbsatz zur $r$/$t$-Rundenzahl-Beziehung ergänzt. Keine neuen offenen Punkte aus Runde 9.*

*Runde 6 ([[06_Findings_Runde6]]) hat 3 weitere Punkte identifiziert und alle 3 direkt gefixt: zwei web-verifizierte Zitierfehler (Alshiekh 2018 Autorenliste, Kanervisto 2020 Autor/Titel/arXiv-ID — beide lösen die zuvor offenen "Literaturangaben unverifiziert"-Punkte auf) sowie eine in sich widersprüchliche Formulierung zur Stochastik-Quelle in Abschnitt 4.2. Keine neuen offenen Punkte aus Runde 6.*

*Runde 5 ([[05_Findings_Runde5]]) hat 10 weitere Punkte identifiziert, davon 5 direkt als handwerkliche Fixes umgesetzt (Kapitel/Abschnitt-Terminologie, Anführungszeichen, Prozent-Notation, DRL-Abkürzung, Smog-Schild-Hervorhebung). Die übrigen 5 sind unten in der Kosmetisch-Liste ergänzt (R5-#6 bis R5-#10) — durchweg Stil-/Methodenfragen ohne eindeutigen Fehler.*

# Offene Punkte — was die Gruppe noch tun muss

← zurück zu [[00_Index]]

**Das hier ist die wichtigste Datei für die Gruppe.** Alles was noch offen ist, aus allen Quellen (Runde 1-4 + altem 67-Befund-Hub), zusammengeführt und dedupliziert. Details/Belege: [[ERLEDIGT]] für bereits Gefixtes, [[99_Findings_Master]] für die volle Historie.

*Runde 4 ([[04_Findings_Runde4]]) hat keine neuen kritischen oder Team-Entscheidungs-Punkte ergeben. Von 9 gefundenen Punkten wurden 6 als klare handwerkliche Fixes direkt umgesetzt; 3 kosmetische Punkte (Terminologie "Zeithorizont"/"Rundenhorizont", Begriff "Punkteschnitt-Generierung", ein Datenpunkt im Parameter-Sweep) sind unten in der Kosmetisch-Liste ergänzt. Die übrigen Punkte aus Runde 1-3 bleiben unverändert offen.*

## 🔴 Kritisch — vor Abgabe zwingend

- **C5 — Matrikelnummern:** 4× `[MATRIKELNR]`-Platzhalter im Titelblatt fehlen. *(bewusst gelassen, reine Dateneingabe)*
- **C6 — Eidesstattliche Versicherung:** Unterschriften aller 4 Gruppenmitglieder fehlen noch.
- **Fazit + Abschnitt 5.1 (Methodik-/Datenkritik):** Als Claude-Code-Entwurf markiert (`% TODO` im .tex, gelb im Word-Dokument). **Muss von der Gruppe in eigenen Worten umformuliert werden**, sonst stimmt die KI-Nutzungserklärung nicht mehr. *(Hub-Querverweis: Finding_07/09/54/61 beschreiben dieselbe Stelle aus verschiedenen Blickwinkeln — kein separater neuer Punkt.)*

## 🟡 Team-Entscheidung nötig

- **Themenstellungs-Framing:** Arbeit rahmt sich als "Neuentwicklung EVO-13" statt "Analyse bestehender Baselines + Tuning". Formulierungsvorschläge liegen im Anhang der Word-Datei. *(Hub-Querverweis: Finding_01 beschreibt dasselbe Framing-Problem an der Einleitung.)*
- **Google-Drive-Kommentare:** Verschickter Link zeigt auf eine technisch kaputte Version (roher LaTeX-Text). Lokale Datei ist sauber, aber Ersetzen in Drive killt vermutlich bestehende Kommentar-Anker. Entscheidung offen: Kommentare vorher manuell sichern vs. neuer Link.

*Erledigt seit Runde 6: Die beiden zuvor unverifizierten Literaturangaben (Alshiekh et al. 2018 Autorenliste, Kanervisto et al. 2020 Autor/Titel/arXiv-ID) wurden per Web-Recherche geprüft und im `.tex` korrigiert — siehe [[06_Findings_Runde6]] und [[ERLEDIGT]].*

## ⚪ Kosmetisch / niedrige Priorität (optional, Zeit erlaubend)

Neu identifiziert beim Hub-Abgleich (67 Rohbefunde), bisher nirgends behandelt:

- **O6 — Markov-Widerspruch:** Z.567 (Kap. 2.5) beschreibt das System als "nicht-Markovsch", Z.458 (Kap. 3.1) modelliert es explizit als "Markov-Entscheidungsprozess (MDP)". Echter Widerspruch, noch nicht aufgelöst. *(Quelle: Hub O6, Findings_16/58)*
- **N5 — Uneinheitliche Bildpfade:** `\includegraphics` nutzt bei 5 Abbildungen den Präfix `images/` (Z.270, 371, 404, 426, 963), bei 4 weiteren keinen (Z.646, 714, 731, 747). Kompiliert vermutlich trotzdem (falls Bilder in beiden Ordnern liegen), aber inkonsistent. *(Quelle: Hub N5, Finding_26)*
- **N4 — Knappe Captions:** Mehrere Abbildungs-/Tabellen-Captions ohne Kernaussage (u.a. fig:subplots Z.714, fig:balance Z.622, fig:allocation Z.685, fig:phase Z.701, tab:sweep Z.717). *(Quelle: Hub N4, Findings_22/23/24/25/28)*
- **N7 — Fehlender Brückensatz:** Übergang Kapitel 4.5 → 5 wirkt abrupt, kein verbindender Satz. *(Quelle: Hub N7, Finding_18)*
- **N6 — Success-Paradox doppelt erklärt:** Kausalpfad wird in Einleitung und Abschnitt 2.2 fast wortgleich wiederholt. *(bereits in [[03_Findings_Runde3]] #7 vermerkt, dort als niedrige Priorität eingestuft — kein neuer Fund, nur zur Vollständigkeit hier aufgeführt)*
- **O3/O4 — Ashby'sches Gesetz / Good-Regulator-Theorem:** Werden an mehreren Stellen (Kap. 2 Rahmen, Kap. 5) als theoretischer Anker verwendet — Hub bewertet das als ggf. überstrapaziert. Subjektive Einschätzung, keine harte Textinkonsistenz gefunden. Nur falls Zeit übrig ist gegenlesen.
- **R4-#7 — "Zeithorizont" vs. "Rundenhorizont":** Beide Begriffe werden synonym für denselben 30-Runden-Horizont verwendet, zu pervasiv verteilt für einen gezielten Fix. *(Quelle: [[04_Findings_Runde4]])*
- **R4-#8 — "Punkteschnitt-Generierung" (Z.723):** Ungewöhnlicher Begriff, unklar ob Fachjargon oder Tippfehler für "AP-Generierung"/"Ertragsfunktionen". *(Quelle: [[04_Findings_Runde4]])*
- **R4-#9 — Sweep-Tabelle ENV\_LOW-Datenpunkt:** Zwei Zeilen mit ENV\_LOW=10 vs. 12 liefern bei identischen übrigen Parametern denselben Balance-Score in allen drei Paarungen — unklar ob echte Robustheit oder unzureichende Variation. *(Quelle: [[04_Findings_Runde4]])*
- **R5-#6 — Kommastellen-Inkonsistenz Balance-Score:** Tabelle~tab:seeds berichtet $B$ mit 4 Nachkommastellen (15,7576), Tabelle~tab:sweep für dieselbe Kennzahl nur mit 2 (13,94 etc.) — methodisch vertretbar (Peak-Wert vs. Mittelwert über N=31), keine blinde Vereinheitlichung. *(Quelle: [[05_Findings_Runde5]])*
- **R5-#7 — Fehlendes Abkürzungsverzeichnis:** Trotz intensiver Nutzung von PPO, LSTM, MCTS, MDP, RL, DRL, AP, DQN, UCT existiert kein Abkürzungsverzeichnis. Strukturelle Ergänzung, Umfang ist Team-Entscheidung. *(Quelle: [[05_Findings_Runde5]])*
- **R5-#8 — Geschütztes Leerzeichen `~` uneinheitlich:** Vor Kapitel-/Abschnittsnummern teils `Abschnitt~2.1`, teils `Kapitel 4.2` ohne `~` — zu viele Stellen (>20) für risikofreie Blind-Korrektur in dieser Runde. *(Quelle: [[05_Findings_Runde5]])*
- **R5-#9 — Zwei Konventionen für "Durchschnitt":** Fließtext (Abschnitt 4.2) schreibt "Durchschnittlich überlebte Runden" aus, Tabellenköpfe (Abschnitt 4.4) nutzen "Ø" — Stilfrage, keine eigenmächtige Vereinheitlichung von Tabellenköpfen. *(Quelle: [[05_Findings_Runde5]])*
- **R5-#10 — Terminologie-Drift "31 Umgebungen/Störszenarien/N=31":** Drei Bezeichnungen für dieselbe Testmenge über Abschnitt 4.2/4.4/5.1 verteilt — bedeutungsgleich, keine harte Inkonsistenz. *(Quelle: [[05_Findings_Runde5]])*
- **R14-#3 — Uneinheitliche Seed-Schreibweise:** "Trainings-Seed" (Z.90/627/631), "Trainingsseeds" (Z.1006/1013) und "Zufallsseeds" (Z.839) für dasselbe Konzept — reine Orthographie, kein inhaltliches Missverständnis möglich, >5 verteilte Stellen für risikofreie Blind-Korrektur in dieser Runde. *(Quelle: [[14_Findings_Runde14]])*
- **R12-#5 — Seed 17 fehlt in Legende `evo13_balance_curves.png`:** Fließtext und Tabelle~tab:seeds nennen sechs Trainings-Seeds (17, 31, 32, 33, 34, 42), die Legende des tatsächlichen Diagramms zeigt aber nur fünf (Seed 17 fehlt). Bilddatei kann nicht blind editiert werden; Team-Entscheidung: Diagramm mit allen 6 Seeds neu erzeugen, oder Text/Tabelle anpassen, falls Seed 17 aus der Trainingskurven-Darstellung bewusst ausgeschlossen wurde. *(Quelle: [[12_Findings_Runde12]])*

## Geprüft und als bereits erledigt / kein Fund eingestuft

Beim Abgleich der übrigen Hub-Kategorien (M3–M5, O1/O2/O5/O7/O8, N1–N3) gegen den aktuellen `hausarbeit.tex`-Stand per Grep:

- **M1, M2, O2, O5, M4, M5:** bereits in Runde 1 gefixt bzw. nie tatsächlich fehlend (Browne-`\bibitem` existiert Z.1154, Vester wird an mehreren Stellen im Fließtext referenziert).
- **M3 (NMCTS-Baseline):** Begriff "NMCTS" kommt im aktuellen Text an keiner Stelle mehr vor — Fund gegenstandslos.
- **N1 (drei vs. vier Forschungsleitfragen):** Aktueller Text spricht durchgängig korrekt von vier Fragen (Z.163, Z.815) — kein Fund mehr.
- **N3 (Labels nie referenziert):** Alle 12 `\label{}` im Dokument werden mindestens einmal per `\ref{}` zitiert — kein Fund mehr.
- **O1 (Reward als harte Nebenbedingung):** Keine entsprechende Formulierung im aktuellen Text gefunden — nicht verifizierbar, vermutlich bereits anders formuliert oder Fund war ungenau.
- **O7/O8 (fehlender Kapitel-4-Einleitungsabsatz / später Hyperparameter-Hinweis):** Strukturelle Stilkritik, keine harte Inkonsistenz — nicht weiterverfolgt (Zeit/Nutzen-Abwägung wie in [[03_Findings_Runde3]]).

Alle übrigen ~45 Einzelbefunde aus `docs/obsidian_hausarbeit/` (Finding_00 bis Finding_66) sind inhaltlich Wiederholungen/Detailvarianten der oben genannten Kategorien (gleiche Stellen mehrfach aus unterschiedlichen Reviewer-Dimensionen gemeldet, z.B. Forschungsleitfragen-Konsistenz erscheint als Finding_11/27/38/52, Browne/Powley-Zitat als Finding_31/36/59, Tabelle-vs-Methodik-Diskrepanz als Finding_17/20/37/39/56) — keine davon bringt einen zusätzlichen, bisher unbehandelten Punkt.
