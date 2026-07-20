---
project: Oekolopoly
subproject: Hausarbeit_Review
status: closed
last_updated: 2026-07-20
---

# Runde 10 — Redundanzen/Wiederholungen-Fokus (2 Funde, 2 gefixt)

← zurück zu [[00_Index]]

Methode: Vollständiger Re-Read von `hausarbeit.tex` (1217 Zeilen) mit
gezieltem Fokus auf Redundanzen: Sätze/Aussagen/Erklärungen, die an
mehreren Stellen fast wortgleich wiederholt werden ohne Mehrwert, sowie
widersprüchliche Wiederholungen derselben Aussage mit leicht anderer
Formulierung. Jeder Fund gegen [[99_Findings_Master]], [[OFFENE_PUNKTE]],
[[ERLEDIGT]] und alle neun Runden-Dateien (01-09) abgeglichen. N6
("Success-Paradox doppelt erklärt", Einleitung vs. Abschnitt 2.2) ist
bereits seit Runde 3 als bekannter, niedrig priorisierter Punkt
dokumentiert und wurde hier nicht erneut als neuer Fund gezählt.

**Hinweis zur Ausbeute:** Nach neun Vorrunden (83 Funde, 55 gefixt) war
der Text bereits mehrfach vollständig durchgelesen, u.a. mit Fokus auf
Argumentationslogik (Runde 6) und Kapitel-Übergänge, wo bereits
mehrere Redundanz-Kandidaten (N6, R3#5 Konfundierung) dokumentiert
wurden. Der gezielte Redundanz-Fokus dieser Runde deckte zwei bisher
unentdeckte, klar abgrenzbare Wiederholungen auf; die meisten
scheinbaren Wiederholungen im Dokument (z.B. wiederholte Nennung von
Checkpoint-Qualifikatoren, die Fazit-Synthese in Abschnitt 4.5, die
Rückverweise auf Abschnitt~5.1 als Methodikkritik) sind didaktisch
notwendige Präzisierungen bzw. bewusste Zusammenfassungen (Synthese-
Abschnitt, Fazit) und wurden nicht als Redundanz-Funde gezählt.

## Ergebnis

| # | Fund | Status | Kategorie | Beleg |
|---|---|---|---|---|
| 1 | **"Jahr 10 bis 12" doppelt im selben Absatz (Abschnitt 2.2).** Der Absatz zur menschlichen Baseline nennt den Schwellenwert für den Systemkollaps zweimal fast wortgleich innerhalb weniger Sätze: "...dass ungeübte wie auch erfahrene menschliche Akteure meist um Jahr 10 bis 12 einen Systemkollaps provozieren..." und wenige Sätze später "Ab einem kritischen Schwellenwert (meist um Jahr 10 bis 12) überlastet die Bevölkerungsdichte...". Die zweite Nennung liefert keine neue Information gegenüber der ersten -- reine Wiederholung ohne Mehrwert innerhalb desselben Absatzes. | ✅ Fixed | Redundanz innerhalb eines Absatzes | Zeile (vor Fix): "Ab einem kritischen Schwellenwert (meist um Jahr 10 bis 12) überlastet..." → "Ab diesem Schwellenwert überlastet..." (verweist auf die bereits im selben Absatz genannte Zeitangabe, keine Bedeutungsänderung) |
| 2 | **Ashby'sches Gesetz zweimal fast wortgleich in zwei aufeinanderfolgenden Absätzen (Abschnitt 5, nach der Verbesserungsschleife-Abbildung).** Absatz 1 (vor Abbildung~\ref{fig:loop}-Kontext): "Nach dem Ashby'schen Gesetz der erforderlichen Varietät (Law of Requisite Variety) kann die Varietät eines Systems nur durch eine entsprechend hohe Varietät des Reglers kontrolliert werden (Ashby, 1956). Übertragen auf die Optimierung von Ökolopoly bedeutet dies, dass eine realitätsnähere und damit komplexere Modellierung auch höhere Anforderungen an den Agenten... stellt." Direkt im nächsten Absatz wird derselbe Zusammenhang nahezu identisch wiederholt: "Die praktische Beherrschbarkeit einer Weiterentwicklung ist dabei durch das Ashby'sche Gesetz der erforderlichen Varietät begrenzt: Wird die Komplexität des Modells Ökolopoly erhöht, muss auch der Agent... eine entsprechend hohe Komplexität aufweisen..." -- beide Absätze sagen im Kern dasselbe (Ashby's Law → Modellkomplexität erfordert Agentenkomplexität), nur der letzte Satz des zweiten Absatzes ("Unklar bleibt daher, bis zu welchem Grad...") liefert tatsächlich neuen Inhalt. Anders als O3/O4 (subjektive Einschätzung "Ashby ggf. überstrapaziert" über das gesamte Dokument verteilt) ist dies eine enge, konkrete Wortwiederholung in zwei direkt aufeinanderfolgenden Absätzen. | ✅ Fixed | Redundanz zwischen zwei aufeinanderfolgenden Absätzen | Zweiter Absatz gekürzt: die vollständige Re-Erklärung des Ashby'schen Gesetzes entfernt, durch Kurzverweis "durch das bereits genannte Ashby'sche Gesetz begrenzt" ersetzt, neuer Inhalt (Unklarheit über den Grad der Modellkomplexität) unverändert erhalten |

## Geprüft, kein neuer Fund (zur Vollständigkeit dokumentiert)

- **Success Paradox (Einleitung vs. Abschnitt 2.2):** Weiterhin vorhanden, bereits seit [[03_Findings_Runde3]] #7 / N6 als niedrige Priorität dokumentiert -- kein neuer Fund, wie in der Aufgabenstellung vorgegeben nicht erneut gezählt.
- **Marathon-Bonus-Erklärung (Abstract, Einleitung RQ1, Abschnitt 3.2):** Drei Erwähnungen, aber mit klar unterschiedlicher Detailtiefe (Kurzfassung im Abstract, Forschungsfrage in der Einleitung, vollständige mathematische Herleitung in 3.2) -- didaktisch sinnvolle Verdichtung, keine wortgleiche Wiederholung, kein Fund.
- **Shielding/Guardian-Beschreibung (Abschnitt 2.6 vs. 3.3):** 2.6 führt das allgemeine Shielding-Konzept theoretisch ein (mit Zitat Alshiekh et al.), 3.3 beschreibt die konkrete Architektur-Umsetzung (Black Sky Shield, Alchemist Burn) -- unterschiedliche Abstraktionsebenen, kein Fund.
- **Isolierte Zuschreibung/Ablationsstudie fehlt (Abschnitt 4.1, 4.3, Fazit (2)):** Jede Stelle verweist im passenden rhetorischen Kontext (Ergebnisdarstellung vs. abschließende Synthese im Fazit) auf denselben methodischen Vorbehalt -- Fazit-Abschnitte sind strukturell dazu da, Kernaussagen zusammenzufassen; keine Wiederholung ohne Zweck, kein Fund.
- **Rückverweise "vgl. Methodikkritik in Abschnitt~5.1" (Z.695, Z.716, Z.864):** Drei separate, jeweils spezifische Verweise auf unterschiedliche Einzelaspekte der Methodikkritik (Checkpoint-Vergleich, fehlende Ablationsstudie, Checkpoint-Auswahl) -- keine inhaltlich identische Wiederholung, sondern unterschiedliche Cross-References, kein Fund.
- **Synthese-Abschnitt 4.5 und Fazit (Kapitel 6):** Beide fassen dieselben vier Forschungsleitfragen-Antworten zusammen, was für einen Ergebnis-Synthese-Abschnitt und ein Fazit strukturell erwartet und üblich ist (kein "Mehrwert-loses" Duplikat, sondern zwei unterschiedliche Funktionsstellen im Dokumentaufbau: Ergebnis-Rückbezug vs. abschließendes Fazit) -- kein Fund.
- **Gute-Regulator-Theorem (Conant \& Ashby, 1970):** Nur einmal im Dokument erklärt (Abschnitt 5), keine Wiederholung.
- **Ashby'sches Gesetz insgesamt (3 Erwähnungen im Dokument: Abschnitt 2, zwei in Abschnitt 5):** Die Erwähnung in Abschnitt 2 (Z.206-212) erfolgt in einem anderen Kontext (allgemeine Systemtheorie-Einführung) und wiederholt nicht wortgleich die Formulierung aus Abschnitt 5 -- bereits unter O3/O4 als "möglicherweise überstrapaziert" dokumentiert (subjektive Einschätzung, kein harter Fund). Die enge Wortwiederholung *innerhalb* Abschnitt 5 (zwei aufeinanderfolgende Absätze) ist der oben gefixte, neue Fund #2 -- die Erwähnung in Abschnitt 2 bleibt unverändert, da sie thematisch als Einführung des Konzepts benötigt wird.

## Zusammenfassung
- **2** neue Funde, gegen die volle 9-Runden-Historie (83 Funde) + Master + alter 67-Befund-Hub dedupliziert.
- **2** direkt gefixt (klare, risikoarme Kürzungen: eine wortwörtliche Wiederholung derselben Zeitangabe im selben Absatz entfernt; eine vollständige Re-Erklärung des Ashby'schen Gesetzes in einem direkt folgenden Absatz auf einen Kurzverweis reduziert, neuer Inhalt beider Stellen vollständig erhalten).
- **0** bewusst offen gelassen, **0** verworfen.
- PDF nach den 2 Fixes 2x mit MiKTeX pdflatex neu kompiliert: **25 Seiten, keine Errors** (nur die aus Vorrunden bekannten harmlosen Overfull/Underfull-hbox-Warnungen, unverändert; kein neuer Fehler durch die Kürzungen).
