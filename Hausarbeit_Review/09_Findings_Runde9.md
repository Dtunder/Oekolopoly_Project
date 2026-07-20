---
project: Oekolopoly
subproject: Hausarbeit_Review
status: closed
last_updated: 2026-07-20
---

# Runde 9 — Formeln/mathematische Notation-Fokus (2 Funde, 2 gefixt)

← zurück zu [[00_Index]]

Methode: Vollständiger Re-Read von `hausarbeit.tex` (1207 Zeilen zu
Rundenbeginn) mit gezieltem Fokus auf mathematische Notation: Konsistenz
von Symbolen/Variablennamen über das gesamte Dokument, Variablennamen-
Kollisionen, Indexkonsistenz (Zeit-/Akteursindizes), Klammerungs-/
Operator-Notation, Einheiten in Formeln, Formel-Nummerierung und
`\eqref`/`\ref`-Konsistenz. Jeder Fund gegen [[99_Findings_Master]],
[[OFFENE_PUNKTE]], [[ERLEDIGT]] und alle acht Runden-Dateien (01-08)
abgeglichen.

**Hinweis zur Ausbeute:** Nach acht Vorrunden (81 Funde, 53 gefixt), von
denen bereits mehrere gezielt Symbolkollisionen behandelt hatten (Runde 1
#3-#5: $S$/$A$/$D$-Kollisionen; Runde 4 #2/#6: $\mathcal{S}$-Nachzügler
und $p$-vs-$D$-Diskrepanz), war zu erwarten, dass die auffälligsten
Notationsprobleme bereits behoben sind. Der Fokus dieser Runde lag daher
auf den bisher nicht gezielt geprüften Detailaspekten: Zeitindex-Notation
zwischen den drei Formeln des Dokuments und der Unterscheidung
Zustandsraum vs. Zustandsinstanz.

## Ergebnis

| # | Fund | Status | Kategorie | Beleg |
|---|---|---|---|---|
| 1 | **Zustandsinstanz-Notation inkonsistent: $\mathcal{S}_t$ vs. $s$.** Die Transitionsfunktion in Abschnitt~3.1 schrieb den Systemzustand zum Zeitpunkt $t$ kalligrafisch als $\mathcal{S}_{t+1} = g(\mathcal{S}_t, a_t)$ -- obwohl der Text unmittelbar zuvor explizit klarstellt, dass die kalligrafische Schreibweise $\mathcal{S}$ *ausschließlich* für den Zustandsraum reserviert ist (zur Abgrenzung von der Einzelgröße Sanierung $S$). Wenige Absätze später (Abschnitt~3.3) wird für exakt dasselbe Konzept (eine konkrete Zustandsinstanz) durchgängig die kleingeschriebene Standardnotation $s$ verwendet: $\pi_\theta(a\vert s)$, $V_\phi(s)$, $R(s,a)$. Damit bezeichnete dasselbe Konzept (Zustand zu einem Zeitpunkt) im selben Dokument zwei unterschiedliche Symbole -- ein Muster analog zu den bereits in Runde 1/4 behobenen $S$/$\mathcal{S}$-Kollisionen, hier jedoch an einer bis dato übersehenen Stelle. | ✅ Fixed | Symbolkonsistenz (Zustandsraum vs. Zustandsinstanz) | Z.467-468 (vor Fix): `\mathcal{S}_{t+1} = g(\mathcal{S}_t, a_t)` → `s_{t+1} = g(s_t, a_t)`, ergänzt um einen erklärenden Satz, der $s_t \in \mathcal{S}$ als kleingeschriebene Zustandsinstanz (konsistent mit $\pi_\theta(a\vert s)$/$V_\phi(s)$/$R(s,a)$ in Abschnitt~3.3) von der kalligrafischen Zustandsraum-Notation $\mathcal{S}$ abgrenzt |
| 2 | **Rundenzähler-Symbol-Drift: $r$ vs. $t$ ohne verbindende Erklärung.** Die Vester-Balance-Formel (Abschnitt~3.2) führt für die "erreichte Rundenzahl" explizit das Symbol $r$ ein (mit Begründung, warum nicht $D$ verwendet wird -- analog zur $p$/$D$-Klärung aus Runde 4). Zwei Absätze weiter verwendet die Marathon-Bonus-Formel für exakt dasselbe Konzept (Erreichen der 30. Runde) jedoch das MDP-Zeitschritt-Symbol $t$ aus der Transitionsfunktion (Abschnitt~3.1): $\mathbb{I}(t = 30)$ -- ohne dass der Zusammenhang zwischen der im selben Kapitel eingeführten Rundenzahl $r$ und dem Zeitschritt $t$ explizit gemacht wird (anders als beim analogen $p$/$D$-Fall, der in Runde 4 eine erklärende Halbsatz-Ergänzung erhielt). | ✅ Fixed | Symbolkonsistenz (Zeitindex) | Z.512-514 (vor Fix): Halbsatz ergänzt: "($t$ bezeichnet hier den MDP-Zeitschritt aus Abschnitt~3.1; am Episodenende entspricht er der oben verwendeten finalen Rundenzahl $r$ der Balance-Formel)" |

## Geprüft, kein neuer Fund (zur Vollständigkeit dokumentiert)

- **Formel-Nummerierung/`\eqref`-Konsistenz:** Alle drei Formeln im Dokument (Transitionsfunktion, Vester-Balance-Formel, Marathon-Bonus-Formel) verwenden durchgängig unnummerierte `\[ ... \]`-Displaymath-Umgebungen, keine `\begin{equation}`. Es gibt daher keine Formel-Labels und keine `\eqref`/`\ref`-Verweise auf Formeln im gesamten Dokument (nur auf Abbildungen/Tabellen, siehe N3 -- weiterhin vollständig, bestätigt Runde 4/8). Dies ist über alle drei Formeln hinweg konsistent gehandhabt (kein Einzelfall mit abweichender Nummerierung) -- kein Fund, da keine Inkonsistenz, sondern durchgängiges Nicht-Nummerieren.
- **Operator-/Klammerungsnotation:** Alle drei Formeln nutzen einheitlich `\cdot` für Multiplikation (nie `*` oder Auslassung), konsistente Klammerhierarchie (`\left[...\right]` in der Balance-Formel, runde Klammern in der Marathon-Bonus-Formel je nach Gruppierungstiefe) -- kein Fund.
- **Einheiten in Formeln:** Alle drei Formeln sind dimensionslose Kennzahlen/Indikatorfunktionen (Balance-Score, Zeitschritt-Indikator, abstrakte Zustandsübergangsfunktion) -- keine physikalischen Einheiten erforderlich, keine Inkonsistenz gefunden.
- **Zustandsvariablen-Symbole ($S$, $P$, $A$, $Q$, $R_{\text{pop}}$, $U$, $B_{\text{pop}}$, $D$):** Alle acht bei Ersteinführung in Abschnitt~2.1 definierten Symbole werden im weiteren Dokument konsistent verwendet (u.a. $Q$ in $N(Q)$, $D$ als Zustandsvariable vs. $p$ als Balance-Formel-Wert bereits seit Runde 4 geklärt). Kein neuer Kollisionsfund.
- **$B$ (Balance-Score) vs. $B_{\text{pop}}$ (Bevölkerung):** Beide Größen teilen sich den Basisbuchstaben $B$, sind aber durch das Subskript `_pop` durchgängig und ohne Ausnahme typografisch unterschieden (analog zum bereits akzeptierten Muster $Q$ vs. $N(Q)$) -- keine tatsächliche Verwechslungsgefahr im Fließtext gefunden, da $B_{\text{pop}}$ ausschließlich in Abbildungscaptions mit Subskript auftritt. Rein subjektive Stilfrage, kein Fund im engeren Sinn.
- **Aktions-/Zustandsraum-Symbole $\mathcal{A}$/$\mathcal{S}$:** Nach dem Fix von Fund #1 durchgängig nur noch für die jeweiligen Räume selbst verwendet, keine weitere Instanz-Verwechslung gefunden.
- **`\label`/`\ref`-Vollständigkeit (Abbildungen/Tabellen):** Weiterhin alle 12 Labels genau einmal definiert und referenziert (bestätigt Runde 4/8, N3) -- kein neuer Fund.

## Zusammenfassung
- **2** neue Funde, gegen die volle 8-Runden-Historie (81 Funde) + Master + alter 67-Befund-Hub dedupliziert.
- **2** direkt gefixt (klare Notationsinkonsistenzen: Zustandsinstanz-Symbol $\mathcal{S}_t$→$s_t$ an die restliche Dokumentkonvention angeglichen; erklärender Halbsatz zur $r$/$t$-Beziehung ergänzt, analog zum $p$/$D$-Präzedenzfall aus Runde 4).
- **0** bewusst offen gelassen, **0** verworfen.
- PDF nach den 2 Fixes 2x mit MiKTeX pdflatex neu kompiliert: **25 Seiten, keine Errors** (nur die aus Vorrunden bekannten harmlosen Overfull/Underfull-hbox-Warnungen, unverändert; kein neuer Fehler durch die Notationsänderungen).
