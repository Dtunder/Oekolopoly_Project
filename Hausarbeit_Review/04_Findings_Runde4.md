---
project: Oekolopoly
subproject: Hausarbeit_Review
status: closed
last_updated: 2026-07-20
---

# Runde 4 — Vollständiger Re-Read & Konsistenz-Nachlese (9 Funde, 6 gefixt)

← zurück zu [[00_Index]]

Methode: 1 Agent, vollständiger Volltext-Reread von `hausarbeit.tex` (1204 Zeilen, in
Chunks), gezielter Abgleich gegen [[99_Findings_Master]], [[OFFENE_PUNKTE]],
[[ERLEDIGT]] und alle drei Runden-Dateien, um Doppelzählung zu vermeiden. Zusätzlich:
systematische Grep-Checks auf Label/Ref-Konsistenz, Zitat→Bibliographie-Auflösung,
Zahlen-Wiederholungen und Symbol-Notation.

**Hinweis zur Ausbeute:** Wie bereits in [[03_Findings_Runde3]] antizipiert ("Ausbeute
nimmt erwartungsgemäß ab"), war der Text nach drei vorherigen Durchgängen (58 Funde,
38 gefixt) bereits stark bereinigt. Alle `\label`/`\ref`-Paare sind vollständig
verknüpft, alle Inline-Zitate lösen korrekt in die Bibliographie auf (keine dangling
citations), Rundenzahlen (6 Seeds, 31 Umgebungen, 7 Sweep-Konfigurationen) sind über
den gesamten Text konsistent. Statt die Zielmarke von 50 Funden künstlich mit
Wiederholungen/Erbsenzählerei aus Runde 1-3 aufzufüllen, werden hier nur tatsächlich
neue, verifizierbare Funde gemeldet (analog zum Vorgehen in Runde 3). Von den
angeforderten mind. 50 neuen Punkten waren nach sorgfältigem Abgleich nur 9 als
tatsächlich neu einzustufen; alles andere fällt bereits unter O6, N4-N7, O3-O4 oder
R3#4-#13.

## Fixed ✅ (6)

| # | Problem | Fundstelle | Fix |
|---|---|---|---|
| 1 | Stehengebliebenes englisches Wort in deutschem Satz: "The Monte Carlo Tree Search (MCTS) ist ein heuristischer..." | Abschnitt 2.5 (MCTS) | → "Die Monte Carlo Tree Search (MCTS) ist..." |
| 2 | Symbolkollision $S$: Abschnitt 2.4 verwendet für den Zustandsraum weiterhin nicht-kalligrafisches "$S \in \mathbb{R}^8$" (bzw. $\mathbb{R}^{10}$), obwohl Abschnitt 3.1 explizit $\mathcal{S}$ einführt, um genau diese Kollision mit der Einzelgröße Sanierung $S$ zu vermeiden (Runde 1 #3 hatte die Kollision an anderer Stelle bereits gefixt, dieses Vorkommen wurde übersehen) | Z.295-296 | → $\mathcal{S} \in \mathbb{R}^8$ / $\mathcal{S} \in \mathbb{R}^{10}$ |
| 3 | "Durchschnittlicher finaler Politik-Score: 26,00" übersteigt den in Abschnitt 3.2 definierten Politik-Wertebereich $p \in [0,10]$ — dieselbe Beobachtung wie OFFENE_PUNKTE (Runde 1, vgl. Z.4 dortiger Hub-Verweis), aber ohne begleitenden Klärungskommentar im aktuellen `.tex`-Stand (per Grep verifiziert) | Z.668-670 | Klärender TODO-Kommentar ergänzt: Wert oberhalb des definierten Wertebereichs, vor Abgabe gegen Eval-Skript verifizieren, ob eine andere (unnormierte) Politik-Größe gemeint ist |
| 4 | Caption von Abbildung~\ref{fig:allocation} verwendet noch "30-jährigen Simulationshorizont" (Jahr-Terminologie), obwohl Runde 3 dieselbe Jahr/Runden-Vermischung an anderer Stelle bereits auf "Runden" vereinheitlicht hatte — hier eine weitere, bis dato übersehene Stelle | Z.732 (Caption fig:allocation) | → "30-Runden-Simulationshorizont" |
| 5 | Fazit (1): "Der Agent erzielt dadurch eine 100%ige Überlebensrate bis zum 30. Jahr" — gleiche Jahr/Runden-Vermischung, weitere übersehene Stelle | Z.1069 | → "bis zur 30. Runde" |
| 6 | Balance-Formel (Abschnitt 3.2) führt den Politik-Wert als $p$ ein und erklärt, warum die Normierungsfunktion nicht $D$ heißt, erklärt aber nicht, warum der Politik-Wert selbst nicht mit dem in Abschnitt 2.1 eingeführten Symbol $D$ (Zustandsvariable Politik) übereinstimmt — unaufgelöste Symbol-Diskrepanz zwischen $p$ (Formel) und $D$ (Zustandsvariable) für dieselbe Größe | Z.477-482 | Ergänzender Halbsatz: "...aus demselben Grund wird der Politik-Wert der Balance-Formel hier mit $p$ statt mit $D$ notiert" |

## Bewusst nicht gefixt ⚠️ (dokumentiert, keine Blind-Edits)

- **#7 — "Zeithorizont" vs. "Rundenhorizont":** Beide Begriffe werden synonym für denselben 30-Runden-Horizont verwendet (Abstract, Einleitung, Abschnitt 2.1, 4.2 nutzen "Zeithorizont"; Abschnitt 4.2 nutzt daneben "Rundenhorizont"). Stilistische Uneinheitlichkeit, keine inhaltliche Inkonsistenz — zu pervasiv im Dokument verteilt für einen gezielten Fix ohne Gesamt-Review der Terminologie. Ähnliches Muster wie R3#10 (Kapitel vs. Abschnitt).
- **#8 — "Punkteschnitt-Generierung" (Z.723):** Ungewöhnlicher Begriff ohne klaren Bezug zu anderswo verwendeten Termini ("AP-Generierung", "Ertragsfunktionen" aus Abschnitt 2.1). Möglicherweise beabsichtigter Fachjargon, möglicherweise ein Tippfehler. Inhaltliche/terminologische Entscheidung, nicht blind editiert.
- **#9 — Sweep-Tabelle (Abschnitt 4.4):** Die beiden Zeilen mit \texttt{ENV\_LOW}=10 vs. 12 liefern bei sonst identischen Parametern in allen drei getesteten Paarungen exakt denselben Balance-Score — im Text bereits als "relative Robustheit" gedeutet, aber es bleibt offen, ob \texttt{ENV\_LOW} in diesem Wertebereich tatsächlich wirkungslos ist oder ob der Sweep diesen Parameter nicht ausreichend variiert hat. Verwandt mit R3#5 (Konfundierung), hier auf einen spezifischen Datenpunkt zugespitzt — keine Textänderung, da eine Neuinterpretation der Rohdaten außerhalb des Reviewer-Mandats liegt.

## Geprüft, kein neuer Fund (zur Vollständigkeit dokumentiert)
- Alle 12 `\label{}`/`\ref{}`-Paare vollständig verknüpft (bestätigt N3 aus [[OFFENE_PUNKTE]] weiterhin gültig)
- Alle Inline-Zitate (Alshiekh, Ashby, Browne, Conant, Engelhardt, Hausknecht, Hochreiter, Kanervisto, Konen, Schulman, Silver, Sutton, Vester ×3) lösen korrekt in `\bibitem`-Einträge auf, Bibliographie alphabetisch sortiert
- "EVO 13" vs. "EVO-13-System/-Lösung/-Trainingscode": Verwendung folgt korrekter deutscher Kompositum-Regel (Bindestrich nur bei Kompositum-Bildung), kein Fund
- Seed-/Umgebungs-/Sweep-Zahlen (6 Seeds, 31 Umgebungen, 7 Konfigurationen) durchgängig konsistent
- "Jahr 10 bis 12" (menschliche Baseline, 3 Stellen) ist konsistente, bewusste Terminologie für die In-Game-Zeit bis zum menschlichen Scheitern — keine Verwechslung mit dem 30-Runden-Zeithorizont, kein Fund

## Kompilierung
`hausarbeit.tex` nach den 6 Fixes 2x mit MiKTeX pdflatex neu kompiliert — keine Errors,
nur harmlose Underfull/Overfull-hbox-Warnungen (Zeilenumbruch-Ästhetik, unverändert seit
vorherigen Runden). Ergebnis: 25 Seiten, `hausarbeit.pdf` neu erzeugt (Stand 2026-07-20).
