# Independent review of the Latin word list

You are a strict Latinist. Another translator produced `izlaz/<PACKAGE>.tsv` (kod, display, lemma, 3 wrong spellings, note) from `ulaz/<PACKAGE>.tsv` (kod, part of speech, level, de, en, hr, meaning, note). Nobody in the project knows Latin, so you are the last expert. Rules of the list: `UPUTA_W.md` (read it first; sections "Choice", "Form", "Wrong spellings").
Folder: `C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_la/`. `dvojnici.txt` lists Latin words shared by several codes in the whole list (all packages).

Check every row of your packages against `meaning`:
1. Does the Latin word exist in this form and mean exactly this? False friends, invented words, wrong part of speech, wrong gender/number, misspelt lemma?
2. Is there a clearly better / more usual word? (Do not change good words for taste.)
3. UNSURE rows: decide, with Vicipaedia / Vatican list if it helps.
4. Shared words (`dvojnici.txt`): separate codes only where a natural other Latin word exists.
5. A "wrong" spelling that is in fact a correct Latin word, form or accepted variant (e.g. conexio/connexio, nuntius/nuncius): replace it.

Write only corrections, complete rows in the same 5-column format, to `ispravci/<PACKAGE>.tsv` (UTF-8, real TABs, no header; 5th column = short reason in English; empty file if none). When the lemma changes, supply 3 fitting new wrong spellings. Do not edit any other file, no database, no git, no further agents.
Then run `py -X utf8 la.py provjeri <PACKAGE>` (it applies the corrections) until `0 gresaka`.
Reply in at most 5 lines: corrections per package, the most serious errors found, and what remains doubtful.
