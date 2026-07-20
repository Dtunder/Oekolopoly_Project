---
project: Oekolopoly
subproject: Hausarbeit_Review
status: closed
last_updated: 2026-07-20
---

# Runde 11 — Sprachstil/Wortwahl/Lesbarkeit-Fokus (0 Funde)

← zurück zu [[00_Index]]

Methode: Vollständiger Re-Read von `hausarbeit.tex` (1213 Zeilen) mit
gezieltem Fokus auf Sprachstil: unklare Formulierungen, Anglizismen ohne
Not, Passiv-Häufung, zu lange Schachtelsätze, Füllwörter, uneinheitliches
Register zwischen Kapiteln, missverständliche Formulierungen. Zusätzlich
gezielte Grep-Suchen nach gängigen Füllwörtern ("eigentlich", "im Grunde",
"quasi", "sozusagen", "letztendlich", "im Endeffekt", "im Prinzip",
"gewissermaßen", "an sich") und nach Passiv-Ballungen. Jeder Kandidat
gegen [[99_Findings_Master]], [[OFFENE_PUNKTE]], [[ERLEDIGT]] und alle
zehn Runden-Dateien (01-10) abgeglichen.

**Hinweis zur Ausbeute:** Nach zehn Vorrunden (85 Funde, 57 gefixt) war
der Text bereits mehrfach vollständig durchgelesen, u.a. mit explizitem
Fokus auf Zahlen/Notation/Formeln/Abbildungen/Redundanzen sowie
Formalia-Kategorien (Runde 5: Kapitel-Terminologie, Anführungszeichen,
Prozent-Notation, Abkürzungen, Fett/Kursiv). Mehrere der jetzt zu
prüfenden Sprachstil-Dimensionen waren dadurch bereits vorab abgedeckt:
uneinheitliches Register/Terminologie ist bereits als R4-#7
("Zeithorizont" vs. "Rundenhorizont"), R3-#10 ("Kapitel" vs. "Abschnitt"),
R5-#9 (Ø-Symbol vs. ausgeschriebenem "Durchschnitt") und R5-#10
("31 Umgebungen/Störszenarien/N=31") dokumentiert; Redundanzen wurden in
Runde 10 gezielt behandelt. Die Grep-Suche nach klassischen Füllwörtern
ergab keinen einzigen Treffer im gesamten Dokument -- der Text enthält
keine der gesuchten Floskeln. Eine gezielte Suche nach Anglizismen ergab
ausschließlich etablierte RL-Fachterminologie (Reward, State, Environment,
Wrapper, Checkpoint, Reward Shaping, Trial-and-Error, Forward Pass,
Action Masking), die im Feld Standardvokabular ist und deren Eindeutschung
den Fachbezug zur zitierten englischsprachigen Literatur (Sutton \& Barto,
Schulman et al., Kanervisto et al. etc.) verschlechtern würde -- kein
"Anglizismus ohne Not", sondern funktional notwendige Fachsprache.

Passivkonstruktionen sind im Dokument vorhanden (u.a. Einleitung,
Abschnitt~2.3/3.3), liegen aber im für eine deutschsprachige
Ingenieurs-/Kybernetik-Hausarbeit üblichen Rahmen und wechseln sich
durchgängig mit aktiven Formulierungen ab (v.\,a. in Kapitel 4 und im
Fazit, wo der Agent als grammatisches Subjekt auftritt: "Der Agent
erzielt...", "Das hybride System lernt..."). Keine Passage wurde als
Passiv-Ballung im Sinne einer Lesbarkeits-Beeinträchtigung identifiziert.
Schachtelsätze mit mehreren eingeschobenen Nebensätzen kommen vor (z.\,B.
Z.104-109, Z.325-328, Z.507-512), sind jedoch bei genauer Prüfung
grammatisch korrekt, eindeutig und ohne Missverständnisrisiko -- typisch
für den wissenschaftlichen Stil des Fachgebiets, kein eigenständiger
Sprachstil-Fehler.

Ein potenzieller Kandidat wurde geprüft und bewusst nicht als Fund
gezählt: Der Übergang Z.583-587 ("...filtert ein regelbasierter
\emph{Guardian} die Aktionskandidaten. Er und die nachgeschalteten
Mechanismen implementieren zwei wesentliche regelbasierte
Sicherheitsfunktionen...") ist stilistisch etwas dicht formuliert, aber
bei genauem Lesen eindeutig: der Guardian *ist* der übergeordnete
Filter-Mechanismus, "die nachgeschalteten Mechanismen" (Black Sky Shield,
Alchemist Burn) implementieren die zwei genannten Funktionen. Eine
Umformulierung würde das Risiko einer unbeabsichtigten Bedeutungsverschiebung
zwischen "Guardian" und seinen zwei Unterkomponenten bergen -- daher
nicht risikoarm genug für einen Blind-Edit in dieser Runde, aber auch kein
hartes Missverständnis, das eine reine Dokumentation als offenen Punkt
rechtfertigen würde.

Abschnitt 5 (Kritische Reflexion) und Kapitel 6 (Fazit) sind laut
Kommentaren im `.tex` (`% TODO ... Claude-Code-Entwurf (C3/C4)`) explizit
zur vollständigen Umformulierung durch die Gruppe vorgesehen (siehe
[[OFFENE_PUNKTE]], Kritisch-Kategorie). Etwaige Registerabweichungen
dieser beiden Abschnitte gegenüber Kapitel 2-4 (z.\,B. leicht
essayistischerer, wertender Ton in Abschnitt~5.2 gegenüber dem
daten-deskriptiven Stil in Kapitel 4) wurden bewusst nicht als
Sprachstil-Fund gezählt, da diese Abschnitte ohnehin vor Abgabe ersetzt
werden und ein Stil-Fix am Wegwerf-Text keinen Mehrwert böte.

## Ergebnis: 0 neue Funde

Keine unklare Formulierung, kein unnötiger Anglizismus, keine
Passiv-Ballung, kein missverständlicher Schachtelsatz, kein Füllwort und
keine bisher undokumentierte Registerabweichung wurde als neuer,
eigenständiger Sprachstil-Fund identifiziert. Es wurde bewusst keine
künstliche Auffüllung vorgenommen -- die ehrliche Ausbeute dieser Runde
ist **0**, analog zu Runde 7 (Zahlen-/Statistik-Fokus).

## Fixes

Keine -- da keine neuen Funde, keine Textänderungen in `hausarbeit.tex`
in dieser Runde.

## Kompilierung

`hausarbeit.tex` unverändert 2x mit MiKTeX pdflatex neu kompiliert
(reiner Health-Check, keine Textänderungen): **25 Seiten, keine Errors**
(nur die aus Vorrunden bekannten harmlosen Overfull/Underfull-hbox-
Warnungen, unverändert).

## Zusammenfassung
- **0** neue Funde (Sprachstil-/Wortwahl-/Lesbarkeits-Fokus, gegen volle
  10-Runden-Historie dedupliziert)
- **0** Fixes
- PDF: 25 Seiten, keine Errors
