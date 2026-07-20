---
project: Oekolopoly
subproject: Hausarbeit_Review
status: closed
last_updated: 2026-07-20
---

# Runde 2 — Aussagen/Kausalität-Fokus (19 Funde, 18 gefixt)

← zurück zu [[00_Index]]

Methode: 1 Agent, Fokus auf Aussagen-Genauigkeit, Kausalbehauptungen, Abstract-vs-Ergebnisteil-Konsistenz.

## Fixed ✅ (18)

| # | Problem | Fix |
|---|---|---|
| 1 | "Robustheit unter stochastischen Schocks" widerspricht deaktivierten Aktionskarten (2.1: deterministisch) | Klargestellt: Stochastizität bezieht sich auf Policy-Sampling/Init, nicht Spielregelwerk |
| 2 | Ablationsstudie ("ohne Sicherheitsschicht kollabiert unweigerlich") als Fakt behauptet, obwohl Fazit sagt sie wurde nie durchgeführt | Als plausible Erwartung umformuliert, fehlende Ablation explizit erwähnt |
| 3 | RQ4 verspricht "mechatronische Systeme", Kapitel 5 behandelt das nie | RQ4 präzisiert + kurzer mechatronischer Absatz in Kapitel 5 ergänzt |
| 4 | Abstract verschmilzt zwei verschiedene Checkpoints (Peak B=15,76 vs. robust B=10,61) zu einer Aussage | Getrennt dargestellt |
| 5 | Unbelegte Kausalbehauptung menschliche Baseline ("Eigene Beobachtungen zeigen") | Als nicht-systematisch erhoben markiert |
| 6 | Unbelegte Heuristik-Baseline-Behauptung | Aussage entfernt (nie getestet) |
| 7 | DQN als Baseline angekündigt, im Ergebnisteil nie gezeigt | Aus Ankündigung entfernt + expliziter Hinweis |
| 8 | Sensitivitäts-"Plateau 8,48" aus nur 2 zufällig identischen Datenpunkten generalisiert | Als unklar/Zufallsbefund markiert |
| 9 | MCTS-Pruning-Mechanismus unbelegt behauptet | Als unbelegte Hypothese markiert |
| 10 | Black-Sky-Shield-Effizienz unbelegt aus Sweep abgeleitet | Attribution als nicht isoliert geprüft markiert |
| 12 | Grammatikfehler/Satzfragment Z.507 | Repariert |
| 13 | "Außerordentlich hohe Konvergenzgeschwindigkeit" unbelegt | Auf Trainingskurven-Beobachtung zurückgestuft |
| 14 | 847 vs. ~10⁹ Aktionskombinationen unerklärt | Aktionsmaskierung als Erklärung ergänzt |
| 15 | Einzelschicht-Zuschreibung (MCTS) widerspricht "alle 3 Schichten nötig" | Auf Zusammenspiel umformuliert |
| 17 | Plural "Paradoxien" im Abstract vs. nur 1 definiertes Paradoxon | → Singular |
| 18 | "Spieljahr 12" vs. "Jahr 10-12" gleiche Quelle, unterschiedliche Präzision | Vereinheitlicht auf "10 bis 12" |
| 19 | RL-Baseline überlebt länger (~14) als Mensch (~12), aber als klar unterlegen dargestellt | Erklärt als Artefakt der Reward-Fehlformulierung, nicht Qualitätsvorsprung |

## Bewusst nicht gefixt ⚠️
- **#11:** Varianz-Behauptung "exakt 0,00" ohne Tabellenspalte — geprüft, als plausibel eingestuft (nicht eindeutig falsch, nur nicht in Tabelle sichtbar)

## Nachträglich behoben (separater Task, nicht Teil der 19)
- 5 von 9 Abbildungen fehlten im Word-Dokument (`hausarbeit_ENTWURF_KOMMENTARE.docx`) — nachträglich alle 9 eingebettet
