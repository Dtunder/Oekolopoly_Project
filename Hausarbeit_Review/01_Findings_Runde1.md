---
project: Oekolopoly
subproject: Hausarbeit_Review
status: closed
last_updated: 2026-07-20
---

# Runde 1 — 6-Dimensionen-Workflow (26 Funde, 14 gefixt)

← zurück zu [[00_Index]]

Methode: Workflow mit 6 parallelen Review-Dimensionen (Widersprüche, Zitate, Fachbegriffe, Überdehnung, Abbildungs-Inhalt, Argumentationslogik), jeweils adversarial verifiziert.

## Fixed ✅ (14)

| # | Problem | Fix |
|---|---|---|
| 1 | Politik-Score 26,00 vs. p_max=10 Diskrepanz | Kommentar + TODO zur Verifikation gegen Eval-Skript ergänzt |
| 2 | "Jeder Seed erreicht Maximum" widerspricht Tabelle (Seed 32 = 15,4545) | → "Mehrzahl der Seeds" |
| 3 | Symbolkollision $S$ (Sanierung vs. Zustandsraum) | → $\mathcal{S}$ für Zustandsraum |
| 4 | Symbolkollision $A$ (Aufklärung vs. Aktionsraum) | → $\mathcal{A}$ für Aktionsraum |
| 5 | Symbolkollision $D$ / $D(q)$ (Politik vs. Lebensqualitäts-Normierung) | → $N(Q)$ |
| 6 | Engelhardt-et-al.-Zuschreibung überzogen | Nur Schwellenwerte referenziert, Rest als eigene Beobachtung markiert |
| 7 | MCTS-Grunddefinition zitiert Silver 2018 (AlphaZero) statt Browne 2012 (MCTS-Survey) | Zitat korrigiert |
| 8 | Architektur-Diagramm zeigt Reihenfolge 3-2-1, Text beschreibt 1-2-3 | Diagramm gedreht |
| 9 | "Burn" vs. "Alchemist Burn" uneinheitlich | Vereinheitlicht |
| 10 | MCTS-Lookahead "5-10" (Diagramm) vs. "10" (Text) | Diagramm an Text angeglichen |
| 11 | "Zwingend erforderlich" aus 2 Datenpunkten abgeleitet | Abgeschwächt |
| 12 | "Statistische Signifikanz" behauptet ohne Test | → "deskriptive Konsistenz" |
| 13 | Robustheits-Overclaim aus n=1 Checkpoint | Qualifiziert, Verweis auf 5.5 |
| 14 | Kapitel-5-Referenzfehler im Fazit (Smog-Schild) | → Abschnitt 4.3 |

## Zusätzlich gefixt (aus Runde 1, war in Master-Zählung mit drin)
- Kapitel-5 "mathematisches Optimum erreicht" (2×) qualifiziert
- Ashby dt./engl. vereinheitlicht (2 Stellen)
- Vester (2002) jetzt referenziert (war unzitierter Bibliography-Eintrag)
- "Innovatives Reward Shaping" neutralisiert

## Bewusst nicht gefixt ⚠️
- Fehlende `\cite{}`-Konvertierung (15 bibitems, reiner Autor-Jahr-Text) — zu groß/riskant für Einzel-Session
- Diagramm-Inhaltscheck (visuell, nicht scriptbar)

## Verworfen ❌ (2 von 28 Rohfunden)
Details in Workflow-Journal, nicht einzeln dokumentiert (Verify-Pass hat sie als nicht belastbar verworfen).
