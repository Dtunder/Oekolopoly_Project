---
project: Oekolopoly
subproject: Hausarbeit_Review
status: active
last_updated: 2026-07-20
---

# Runde 12 — Diagramm-/Abbildungs-Achsenbeschriftungen & Legenden-Text vs. Fließtext (4 neue Funde, 3 gefixt, 1 dokumentiert)

← zurück zu [[00_Index]]

Methode: Enger Unterfokus gegen die volle Dedup-Basis (Runde 1-11 +
[[99_Findings_Master]] + [[OFFENE_PUNKTE]] + [[ERLEDIGT]]): Achsenbeschriftungen,
Legenden-Bezeichner und Farbkodierungs-Erklärungen der Abbildungen vs. deren
Beschreibung/Interpretation im Fließtext. Anders als Runde 8 (die nur die
Caption-Texte selbst prüfte, ohne Zugriff auf die tatsächlichen Plot-Bilder)
wurden diesmal die vier datengetriebenen Diagramme visuell geöffnet
(`Final_Sovereign_Champion/evo13_balance_curves.png`,
`oekolopoly_trajectory_subplots.png`, `oekolopoly_action_allocation.png`,
`oekolopoly_phase_space.png` — referenziert im .tex ohne `images/`-Präfix, siehe
N5) und Legenden/Achsentitel gegen Caption und Fließtext abgeglichen. Die vier
statischen Konzept-Diagramme in `docs/images/` (RL-Loop, LSTM, MCTS, Shield)
sowie das Architektur-Schaubild und die Verbesserungsschleife wurden ebenfalls
gegengelesen (bereits in Runde 8 geprüft, hier erneut bestätigt: keine neuen
Funde dort).

## Funde

| # | Fund | Stelle | Status |
|---|---|---|---|
| 1 | `fig:balance` ist tatsächlich zweigeteilt (oberes Panel: Balance-Score $B$ mit Referenzlinie "Optimum 15,76"; unteres Panel: überlebte Runden $r$ mit Referenzlinie "Ziel: Runde 30"). Die Caption beschrieb nur das obere Panel (Achsen, Referenzlinie) und erwähnte das untere Panel/dessen abweichende y-Achse und Referenzlinienbedeutung mit keinem Wort. | Z.657 (Caption fig:balance) | ✅ Gefixt |
| 2 | `fig:subplots`-Caption nennt pro Panel nur je eine Variable ("(A) Lebensqualität $Q$", "(B) Umweltbelastung $U$", "(C) Bevölkerung $B_{\text{pop}}$"), tatsächlich zeigt die Legende in jedem Panel 2-3 Variablen (A: Sanierung, Aufklärung/Bildung, Lebensqualität; B: Produktion, Umweltbelastung, Politik; C: Bevölkerung, Vermehrungsrate) — Caption unvollständig gegenüber der tatsächlichen Legende. | Z.725 (Caption fig:subplots) | ✅ Gefixt |
| 3 | Fließtext zu Subplot B (Abschnitt "Phasenraumanalyse") nennt die Variable "Umweltqualität", während Panel-Titel, Legende ("Umweltbelastung (Env)") und die Caption sowie die spätere Phasenraum-Abbildung (`fig:phase`) durchgängig "Umweltbelastung" verwenden — Begriffs-Inkonsistenz (Qualität vs. Belastung sind semantisch tendenziell gegensätzlich gepolt) zwischen Fließtext und Legende/Caption. | Z.719 (Fließtext vor fig:subplots) | ✅ Gefixt |
| 4 | `fig:allocation`-Caption und der zugehörige Fließtext-Absatz beschreiben nur die Aufklärungs-/Bildungsinvestition zu Beginn sowie die spätere Sanierungs-/Lebensqualitätsstabilisierung; die Legende zeigt jedoch, dass "Produktion (Pr)" über den gesamten 30-Runden-Verlauf durchgehend die mit Abstand größte Aktionspunkte-Kategorie ist (dominante orangene Fläche) — weder Caption noch Fließtext erwähnen diese dominante Serie. | Z.729-737 (Fließtext), Z.742 (Caption fig:allocation) | ✅ Caption gefixt (Fließtext-Absatz bewusst unverändert gelassen, da inhaltlich mehr als reine Caption-Ergänzung betroffen wäre) |
| 5 | Legenden-Diskrepanz `fig:balance`: Fließtext (Abschnitt "Konvergenz zum kybernetischen Optimum") und Tabelle~\ref{tab:seeds} nennen **sechs** Trainings-Seeds (17, 31, 32, 33, 34, 42), von denen Seed 17 laut Tabelle exakt das Formel-Maximum $B=15{,}7576$ erreicht. Die Legende des tatsächlichen Diagramms `evo13_balance_curves.png` zeigt jedoch nur **fünf** Kurven/Legendeneinträge (Seed 31, 32, 33, 34, 42) — Seed 17 fehlt in der Abbildung vollständig (auch nicht als überlappende, aber ununterscheidbare Linie erkennbar benannt). | Legende `evo13_balance_curves.png` vs. Z.619-623 (Fließtext) und Tabelle~tab:seeds Z.633 | ⚠️ Dokumentiert, nicht blind gefixt (Bilddatei kann nicht verändert werden; ob Seed 17 in der Rohdatei fehlt oder nur in der Legende weggelassen wurde, ist ohne Zugriff auf das Plot-Skript nicht sicher zu klären — Team-Entscheidung: Diagramm neu erzeugen mit allen 6 Seeds, oder Tabellentext anpassen) |

## Ehrliches Ergebnis

**4 neue, wirklich neue Funde** im engen Fokusbereich (Achsen/Legenden vs.
Fließtext), zusätzlich **1 weiterer, eng verwandter Legenden-vs-Tabellen-Fund**
(#5), der beim visuellen Öffnen der Diagramme mit auffiel und hier
mitdokumentiert wird, da er ebenfalls eine Legenden-Text-Diskrepanz betrifft.
3 der 4 Kern-Funde (#1-3) sind klare, risikoarme Caption-/Terminologie-Fixes
und wurden direkt umgesetzt. Fund #4 wurde nur in der Caption gefixt (Ergänzung
"Produktion als Basisinvestition"), der Fließtext-Absatz selbst blieb
unangetastet, um den Scope konservativ zu halten. Fund #5 ist der einzige
Punkt, der eine Team-Entscheidung erfordert (Bilddaten-Regenerierung oder
Text-/Tabellenanpassung) und wurde bewusst nicht blind editiert.

Kein Fund bei: allen vier statischen Konzept-Diagrammen (RL-Loop, LSTM, MCTS,
Shield — keine datenbasierten Achsen/Legenden, nur schematische Beschriftungen,
bereits in Runde 8 bestätigt konsistent), dem Architektur-Schaubild
(`fig:architektur`, ASCII-Schema ohne Legende) und der Verbesserungsschleife
(`fig:loop`, Ablaufdiagramm ohne Achsen). `fig:phase` (Phasenraum-Attraktor)
ist konsistent zwischen Achsentiteln ("Umweltbelastung (Env)", "Bevölkerung
(Pop)"), Caption und Fließtext — kein Fund. Die im Fließtext behauptete
"geschlossene Grenzzyklus"-Charakterisierung der Phasenraum-Trajektorie wirkt
bei visueller Betrachtung eher wie ein einzelner offener Spiralbogen über 30
Runden als ein tatsächlich geschlossener, wiederkehrender Zyklus — dies ist
jedoch eine subjektive Interpretationsfrage (eine einzelne 30-Runden-Simulation
kann per Definition keinen im mathematischen Sinne "geschlossenen" Zyklus
zeigen) und wird hier nur als Beobachtung vermerkt, nicht als harter Fund
gezählt oder gefixt.

Details/Quelle: Bilder unter
`G:\Meine Ablage\Antigravity\Oekolopoly_Project\Final_Sovereign_Champion\` (nicht
`docs/images/`, siehe weiterhin offener Punkt N5 zur Bildpfad-Inkonsistenz).
