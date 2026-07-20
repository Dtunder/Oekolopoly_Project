1. **Focus on highlighting consistency** of specific terms (Guardian, Marathon-Bonus, Success Paradoxon, Black Sky Shield, Alchemist Burn, Smog-Schild).
2. Based on Findings R5, there was a rule applied to emphasize "Smog-Schild" on the first mention (Z.177). Let's trace how these terms are formatted:
    - **Smog-Schild**:
      - Z.177: `\emph{Smog-Schild}`
      - Z.848: `Smog-Schild` (no emphasis)
      - Z.929: `\emph{Smog-Schilds}`
      - Z.1029: `Smog-Schilds` (no emphasis)
      - Z.1096: `\emph{Smog-Schild}`
      *Inconsistency*: Some instances are emphasized, others are not.
    - **Guardian / Sovereign Guardian**:
      - Z.83: `Guardian` (no emphasis)
      - Z.173: `(Sovereign Guardian)` (no emphasis)
      - Z.415, 436 (`Guardian`), 530, 542, 557, 583, 585 (`\emph{Guardian}`), 697, 736, 765 (`\emph{Sovereign Guardians}`), 775, 838, 1083.
      *Inconsistency*: Most are not emphasized, but some are `\emph{Guardian}` or `\emph{Sovereign Guardian}`. Wait, in R5 it was mentioned that "Success Paradox" and "Sovereign Guardian" are emphasized on first introduction? Let's check R5: "analog zu 'Success Paradox' und 'Sovereign Guardian', die bei Ersteinführung emphasiert werden." But currently, Z.138 `\emph{Success Paradox}` (first intro) is emphasized. And Z.233 `\emph{Success Paradox}`. Z.453 `\emph{Sovereign Guardian}`.
      If the rule is "emphasize only on first mention", then later uses should NOT be emphasized. Or maybe they are randomly emphasized? Let's standardize them. Usually, special concepts get `\emph{}` on first mention, then normal text. But wait, R5 finding 5 says: "Begriff "Smog-Schild" wird bei seiner allerersten Nennung in der Einleitung (Z.177, Forschungsleitfrage 3) nicht hervorgehoben, obwohl er später im Dokument (Z.920, 1090) durchgängig mit `\emph{}` ausgezeichnet wird — analog zu "Success Paradox" und "Sovereign Guardian", die bei Ersteinführung emphasiert werden." Wait, R5 changed Z.177 to `\emph{Smog-Schild}`. But it also implies that the authors' intention was to highlight them *consistently* or at least on first introduction. If they are highlighted *randomly* throughout the text, that's an inconsistency.
      Let's look at all occurrences:
      - **Success Paradox / Success Paradoxon**:
        - Z.138: `\emph{Success Paradox}`
        - Z.224: `Success Paradoxon` (in subsection title)
        - Z.233: `\emph{Success Paradox}`
        - Z.711: `Success Paradox`
        - Z.1098: `Success Paradox`
        *Finding*: Z.233 is emphasized again even though it was already emphasized in Z.138.
      - **Sovereign Guardian / Guardian**:
        - `\emph{Sovereign Guardian}`: Z.435 (wait, `\emph{Sovereign Guardian}` in Z.435-436 is split across lines), Z.453
        - `\emph{Guardian}`: Z.585
        - `\emph{Sovereign Guardians}`: Z.764-765
        - Without `\emph{}`: Z.83, 173, 530, 542, 557, 583, 697, 736, 775, 838, 1083.
        *Finding*: Highly inconsistent. Z.435, 453, 585, 764 use `\emph{}`, but others don't.
      - **Marathon-Bonus**:
        - Never emphasized in the text, except maybe in titles or not at all.
        - Let's grep for `\emph{Marathon-Bonus}` or `\textbf{Marathon-Bonus}`. It seems there are none. Wait, Z.514 `\textbf{Die EVO-13-Lösung: Marathon-Bonus.}`. So maybe "Marathon-Bonus" doesn't need `\emph{}`, as it's not a named proper noun like the others? But it is a key term.
      - **Black Sky Shield / Alchemist Burn**:
        - Z.557: `Black Sky Shield / Alchemist Burn` (inside an ASCII box)
        - Z.589: `\textbf{Black Sky Shield:}`
        - Z.592: `\textbf{Alchemist Burn:}`
        *Finding*: These only appear as bold list items and in the ASCII box. That seems consistent.
    - **Smog-Schild**:
      - Z.177: `\emph{Smog-Schild}`
      - Z.848: `Smog-Schild`
      - Z.929: `\emph{Smog-Schilds}`
      - Z.1029: `Smog-Schilds`
      - Z.1096: `\emph{Smog-Schild}`
      *Finding*: Randomly emphasized in Z.177, 929, 1096, but not in 848, 1029.

3. **Plan of Action (Fixes)**:
   - Establish a clear rule: Emphasize these specific game/model concepts (`\emph{}`) **only upon their very first introduction** in the main text (and maybe in titles if bold, but standard text should be normal after first mention). Or, alternatively, if the authors intend to *always* emphasize them (which happens with Smog-Schild and Success Paradox), we could remove the extra emphases to strictly follow "first mention only", or add them everywhere.
   Wait, academic standard in German is: italicize foreign words/special terms on *first use* to define them, then use normal font.
   Let's check `Success Paradox`:
   First use Z.138: `\emph{Success Paradox}`. Second use Z.233: `\emph{Success Paradox}`. Third use Z.711: `Success Paradox`. Fourth use Z.1098: `Success Paradox`.
   Let's fix it to be emphasized *only on first use*:
   - Change Z.233: `\emph{Success Paradox}` -> `Success Paradox`.
   Let's check `Sovereign Guardian` / `Guardian`:
   First use Z.83: `Guardian`. Wait, it's not emphasized! Let's emphasize it: `\emph{Guardian}`.
   First use of Sovereign Guardian Z.173: `Sovereign Guardian`. Not emphasized. Let's emphasize it: `\emph{Sovereign Guardian}`.
   Then remove `\emph{}` from Z.435/436, Z.453, Z.585, Z.764.
   Let's check `Smog-Schild`:
   First use Z.177: `\emph{Smog-Schild}` (done in R5).
   Later uses: Z.848 (none), Z.929 (emph), Z.1029 (none), Z.1096 (emph).
   Let's remove `\emph{}` from Z.929 and Z.1096.
   Let's check `Marathon-Bonus`:
   First use Z.80: `Marathon-Bonus`. Not emphasized. Let's make it `\emph{Marathon-Bonus}`? Wait, if Marathon-Bonus is never emphasized anywhere except in bold paragraph headings, maybe it's not treated as a special term in the same way. The prompt specifically asks about consistency of highlights for these terms: "Fokus: Konsistenz von Hervorhebungen (textbf und emph) bei Fachbegriffen wie Guardian, Marathon-Bonus, Success Paradoxon, Black Sky Shield, Alchemist Burn, Smog-Schild". So I must address them all.
   If Marathon-Bonus is completely without `\emph{}` in the text, it's actually *consistent* (consistently un-highlighted). But maybe the instruction implies they *should* be highlighted? Let's highlight the first occurrence of `Marathon-Bonus` at Z.80: `\emph{Marathon-Bonus}`. Or leave it consistent? No, the rule "highlight at first introduction" should apply to all of them for true consistency.

Let's summarize the intended fixes:
- Z.80: `Marathon-Bonus` -> `\emph{Marathon-Bonus}` (First use)
- Z.83: `Guardian` -> `\emph{Guardian}` (First use)
- Z.138: `\emph{Success Paradox}` (Already correct, first use)
- Z.173: `Sovereign Guardian` -> `\emph{Sovereign Guardian}` (First use of full name)
- Z.233: `\emph{Success Paradox}` -> `Success Paradox` (Remove, 2nd use)
- Z.435-436: `\emph{Sovereign Guardian}` -> `Sovereign Guardian` (Remove)
- Z.453: `\emph{Sovereign Guardian}` -> `Sovereign Guardian` (Remove)
- Z.585: `\emph{Guardian}` -> `Guardian` (Remove)
- Z.764-765: `\emph{Sovereign Guardians}` -> `Sovereign Guardians` (Remove)
- Z.929: `\emph{Smog-Schilds}` -> `Smog-Schilds` (Remove)
- Z.1096: `\emph{Smog-Schild}` -> `Smog-Schild` (Remove)
- Black Sky Shield / Alchemist Burn: introduced in ASCII art Z.557, then in Z.589/592 as `\textbf{}`. This is consistent as they are only used as list items.

Wait, are there other occurrences of Marathon-Bonus?
Z.80, Z.168, Z.517, Z.648, Z.830, Z.1022, Z.1076. All are NOT emphasized. Let's just emphasize the first one (Z.80) to match the "highlight first introduction" convention of the document.

Let's refine the plan:
1. Define the rule: "Fachbegriffe werden bei ihrer ersten Erwähnung im Fließtext mit `\emph{}` hervorgehoben, danach in normaler Schrift gesetzt. `\textbf{}` wird nur für Absatzüberschriften/Listenelemente genutzt."
2. Analyze and list the inconsistencies based on this rule.
3. Fix the inconsistencies in `docs/hausarbeit.tex`.
4. Compile twice with pdflatex.
5. Create `16_Findings_Runde16.md` documenting the findings and fixes.
6. Update `00_Index.md`, `ERLEDIGT.md`, `OFFENE_PUNKTE.md`, `99_Findings_Master.md`.
