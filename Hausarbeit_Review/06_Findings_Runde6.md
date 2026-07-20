---
project: Oekolopoly
subproject: Hausarbeit_Review
status: closed
last_updated: 2026-07-20
---

# Runde 6 — Zitate/Referenzen, Kapitel-Übergänge, Argumentationslogik

← zurück zu [[00_Index]]

Methode: 1x Agent, vollständiger Re-Read von `hausarbeit.tex` (1207 Zeilen) in Chunks,
mit gezieltem Fokus auf drei bisher weniger systematisch geprüfte Kategorien:
Zitate/Referenzen-Konsistenz (inkl. `\cite`/`\bibitem`-Abgleich und — neu gegenüber
Runde 1-5 — **Web-Verifikation der beiden seit Runde 3 als "unverifiziert" markierten
Literaturangaben**, da diesmal Internetzugriff zur Verfügung stand), Kapitel-Übergänge
(abrupte Sprünge, fehlende Brückensätze) und Argumentationslogik (Schlussfolgerungen,
die nicht sauber aus dem vorherigen Absatz folgen, Redundanzen). Jeder Fund wurde gegen
[[99_Findings_Master]], [[OFFENE_PUNKTE]], [[ERLEDIGT]] und alle fünf Runden-Dateien
abgeglichen.

**Hinweis zur Ausbeute:** Nach fünf Vorrunden (77 Funde, 49 gefixt) war die Zitat-Struktur
bereits weitgehend stabil (Runde 4 bestätigte: keine dangling citations, alle Labels
verknüpft). Die entscheidende neue Erkenntnisquelle dieser Runde war der Web-Zugriff, der
zwei seit Runde 3 offene Verifikations-Vorbehalte auflösen konnte — beide bestätigten sich
als echte Fehler. Kapitel-Übergänge und Argumentationslogik selbst lieferten nur einen
weiteren, engen Fund; die in Runde 3-5 bereits dokumentierten strukturellen Fragen (N7
Brückensatz 4.5→5, O7/O8 fehlender Kapitel-4-Einleitungsabsatz) bleiben unverändert
gültig und wurden nicht erneut gezählt.

## Ergebnis

| # | Fund | Status | Kategorie | Beleg |
|---|---|---|---|---|
| 1 | **Alshiekh et al. (2018) — Autorenliste falsch.** Bibliography nannte "Alshiekh, M., Mukadam, M., Yentürk, M., Topcu, U., & Niekum, S." Web-Verifikation (dblp: `AlshiekhBEKNT18`, AAAI-18, S. 2669–2678) bestätigt die tatsächlichen Autoren als Alshiekh, **Bloem, Ehlers, Könighofer**, Niekum, Topcu — "Mukadam" und "Yentürk" existieren in der echten Autorenliste nicht. Damit bestätigt sich der seit [[03_Findings_Runde3]] (#2) unverifiziert offen gelassene Verdacht. | ✅ Fixed | Zitate/Referenzen | Z.1149-1152: Autorenliste korrigiert zu „Alshiekh, M., Bloem, R., Ehlers, R., Könighofer, B., Niekum, S., \& Topcu, U.", Seitenangabe 2669–2678 ergänzt |
| 2 | **Kanervisto et al. (2020) — komplette Zitat-Verwechslung.** Bibliography nannte Titel „Action Masking in Reinforcement Learning", dritten Autor „Schraner, Y." und arXiv-ID `2006.14171`. Web-Verifikation zeigt: (a) der echte dritte Autor ist **Hautamäki**, nicht Schraner (bestätigt den Verdacht aus [[03_Findings_Runde3]] #3); (b) der echte Titel des Kanervisto-Papers ist „**Action Space Shaping in Deep Reinforcement Learning**" mit arXiv-ID `2004.00980`; (c) arXiv `2006.14171` gehört zu einem **komplett anderen Paper** ("A Closer Look at Invalid Action Masking in Policy Gradient Algorithms", Huang & Ontañón, 2020) — reine Zahlendreher-artige Verwechslung, keine bloße Namensungenauigkeit. Dies ist ein bisher unentdeckter, schärferer Fund als der ursprüngliche R3-Verdacht (der nur den dritten Autornamen betraf). | ✅ Fixed | Zitate/Referenzen | Z.1180-1182: Titel, dritter Autor und arXiv-ID korrigiert |
| 3 | **Widersprüchliche Formulierung zur Stochastik-Quelle in Abschnitt 4.2.** Der Absatz vor der Kennzahlen-Liste stellt klar, dass sich die Umgebungsstichprobe nur in Policy-Sampling/Trainingsinitialisierung unterscheidet und die (deaktivierten) Zufalls-Aktionskarten im Spielregelwerk unverändert deaktiviert bleiben ("nicht auf Zufallsereignisse im Spielregelwerk selbst"). Zwei Absätze später wird jedoch dieselbe Robustheit mit "Selbst unter stochastischen Fluktuationen und **unvorhergesehenen Systemereignissen**..." zusammengefasst — eine Formulierung, die durch das deterministische Regelwerk gerade nicht gedeckt ist und die vorangehende Klarstellung sprachlich wieder aufweicht/überzeichnet. Verwandtes Muster wie R2#1 (dort: Abstract vs. Ergebnisteil), hier aber innerhalb desselben Abschnitts. | ✅ Fixed | Argumentationslogik | Z.688-690: „stochastischen Fluktuationen und unvorhergesehenen Systemereignissen" → „der hier untersuchten Stochastizität in Policy-Sampling und Trainingsinitialisierung" (deckt sich jetzt wörtlich mit der Klarstellung in Z.665-668) |

## Geprüft, kein neuer Fund (zur Vollständigkeit dokumentiert)

- **`\cite`/`\bibitem`-Vollständigkeit:** Alle 15 `\bibitem`-Einträge (alshiekh2018, ashby1956, browne2012, conant1970, engelhardt2023, hausknecht2015, hochreiter1997, kanervisto2020, konen2024, schulman2017, silver2018, sutton2018, vester1984, vester1999, vester2002) werden mindestens einmal im Fließtext referenziert; keine verwaisten Bibliography-Einträge, keine unaufgelösten Autor-Jahr-Zitate. Bestätigt Runde 4.
- **Silver et al. (2018) — zweite Verwendung (Z.383):** Neben der in Runde 1 korrigierten MCTS-Grunddefinition (jetzt korrekt Browne 2012, Z.380) zitiert Z.383 Silver et al. 2018 erneut, um MCTS im Kontrast zu reinen DRL-Agenten zu charakterisieren. Da AlphaZero (Silver et al., 2018) explizit MCTS mit gelernten Bewertungsfunktionen kombiniert, ist diese zweite Verwendung sachlich vertretbar (kein Fund, anders als die in Runde 1 korrigierte Erstverwendung).
- **Kapitel-Übergänge (alle 5 Hauptübergänge 1→2, 2→3, 3→4, 4→5, 5→6):** 1→2, 2→3 und 5→6 sind durch explizite Vorschau-/Rückbezugssätze sauber verbunden. 3→4 (kein Einleitungsabsatz vor 4.1) und 4→5 (Übergang wirkt knapp) sind bereits als O7/O8 bzw. N7 in [[OFFENE_PUNKTE]] dokumentiert — keine neuen Übergangsprobleme gefunden.
- **Konen/Engelhardt-Zitate (arXiv-Ebene nicht geprüft):** Nur die beiden bereits als "unverifiziert" markierten Zitate (Alshiekh, Kanervisto) wurden gegen externe Quellen geprüft, da dies der einzige offene Verifikations-Vorbehalt aus den Vorrunden war. Engelhardt et al. (2023), Konen et al. (2024), Schulman et al. (2017), Hochreiter & Schmidhuber (1997), Sutton & Barto (2018), Hausknecht & Stone (2015), Browne et al. (2012) und Conant & Ashby (1970) wurden stichprobenartig auf Plausibilität (Titel/Jahr/Venue) geprüft, keine Auffälligkeiten.
- **Redundanz Success Paradox (Einleitung vs. 2.2):** Weiterhin vorhanden, bereits in [[03_Findings_Runde3]] #7 / N6 dokumentiert — kein neuer Fund.
- **Konfundierte Sweep-Parameter (Abschnitt 4.4):** Weiterhin vorhanden, bereits als R3#5 dokumentiert — kein neuer Fund.

## Zusammenfassung
- **3** neue Funde, alle gegen die volle Historie (Runde 1-5 + Master + alter 67-Befund-Hub) dedupliziert.
- **3** direkt gefixt — zwei sind klare, jetzt web-verifizierte Zitierfehler (vorher als unverifizierter Verdacht offen), einer ist eine in sich widersprüchliche Formulierung, die durch wörtlichen Abgleich mit der beabsichtigten Klarstellung im selben Abschnitt behoben wurde.
- **0** bewusst offen gelassen, **0** verworfen.
- Damit sind die beiden letzten "Literaturangaben unverifiziert"-Punkte aus [[OFFENE_PUNKTE]] (🟡 Team-Entscheidung nötig) jetzt aufgelöst und können aus der Liste entfernt werden.
- PDF nach den 4 Textänderungen (2 Bibliography-Korrekturen + 1 Formulierungs-Fix) 2x mit MiKTeX pdflatex neu kompiliert: **25 Seiten, keine Errors** (nur bereits aus Vorrunden bekannte Overfull/Underfull-hbox-Warnungen, unverändert).
