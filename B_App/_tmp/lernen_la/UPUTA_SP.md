# Independent review of the Latin sentences and descriptions

You are a strict Latinist. Another translator wrote `izlaz/<PACKAGE>.tsv` from `ulaz/<PACKAGE>.txt`. Nobody in the project knows Latin, so you are the last expert.
Read `UPUTA_SF.md` first (rules and format). Folder: `C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_la/`.

Read every row of your packages next to its German/English source and look for real errors:
1. Grammar: wrong endings, case after preposition or verb, agreement, gender, principal parts, non-existent verb forms, mood/tense in subordinate clauses, suus/eius, deponents.
2. Meaning: content changed, something missing, false friend, wrong word, literal Germanism/Anglicism that a Latinist would not understand.
3. The gap: not the fixed LATIN word, or the wrong form for the sentence.
4. Distractors: not the correct inflected form of the code's LATIN word, not the same grammatical form as the gap, or ALSO a correct answer in Latin (then replace by another code of the same part of speech from the package).
5. Description: contains the target word or its root, or does not lead to the word, or is misleading.
6. Spelling: macrons, `j`, u/v, non-Latin leftovers.
7. **`PROMJENE.txt`**: some fixed words were replaced after the translation. Every affected row listed there for your packages must be brought to the new word (gap, sentence, distractor form), and must then have four different forms and only one correct answer. `ulaz/` already shows the new words.
8. levir / glos: let sentence and description fit the Latin meaning (husband's brother / husband's sister).
Do NOT change correct Latin for taste or style.

Write only corrected rows, complete, in the same format (`S<TAB>id<TAB>sentence<TAB>code:form|code:form|code:form` / `F<TAB>id<TAB>text`) to `ispravci_S/<PACKAGE>.tsv` (UTF-8, real TABs, no header, no comments; empty file if none). Do not edit any other file, no database, no git, no further agents.
Then run `py -X utf8 la.py provjeri <PACKAGE>` (it applies the corrections) until `0 gresaka` (a report "opis mozda sadrzi trazenu rijec" may stay only if the word is truly unrelated).
Helper scripts, if you need any: only in `provjera/<PACKAGE>/`, never in the shared scratchpad (other agents work in parallel).
Reply in at most 5 lines: corrections per package, the kinds of error, whether a fixed LATIN word itself is wrong (code + better word).
