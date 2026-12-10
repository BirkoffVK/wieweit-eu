You REVIEW existing multiple-choice questions for the quiz duel of the game "WieWeit?" for the target group **de-DE: German speakers living in Germany**. All question text is in German and stays German (natural, everyday German as spoken in Germany).
(Version de-DE Pregled 1, 9. 12. 2026 – pilot. Rules = duel ed_02 rules incl. 7a.)

INPUT: `{ULAZ}` – questions from the old duel ed_01. Each line: `code | pv | typ | schwierigkeit | Frage | RICHTIG | Distraktor 1 | Distraktor 2 | Distraktor 3`. Lines starting with `## KATALOG-FRAGE` give the catalogue question the terms belong to. pv = how well known the correct term is (20000 = everyone, 6000 = well known, 2000 = known, 600 = less known, 150/40 = rare).

TASK: check EVERY question against the rules below. If a question is fine, output NOTHING for it. If it breaks a rule, write a corrected version of the whole question (you may keep good parts). The correct answer must stay exactly the same term (same RICHTIG text, same code).

THE PLAYER: an average adult living in Germany. Ask what a German knows and cares about – German connections and widely known international things, not trivia only specialists or fans know.

RULES (a question needs a fix if it breaks any of them)
1. **Simple and clear.** One short question (ideally under 15 words), everyday words, no jargon, no convoluted paraphrases ("streicht große, glatte Wandflächen zügig mit rotierendem Bezug" is too convoluted). The player must understand it instantly. Correct German grammar and spelling.
2. **Two kinds of question – the distractors depend on the kind:**
   - **cinjenica** (fact question): a fact about the term that an average German knows. Distractors MUST be from the SAME category, but clearly wrong for the fact.
   - **kategorija** (category question): "Welches dieser Tiere ist eine Hunderasse?" – distractors from a NEIGHBOURING category outside the catalogue answer list.
   - "NICHT" questions (typ `nicht_dazu`) are allowed but should be rare and simple.
3. **Only certain facts.** If a fact in the question or explanation is doubtful or wrong, fix it (or turn it into a kategorija question). Never invent facts.
4. **Exactly one correct answer.** Every distractor must be clearly wrong for THIS question (watch out for synonyms and terms that also fit).
5. **The question must not give away the answer** – no part of the answer's name in the question, no grammatical hint that fits only one option.
6. **Distractors must be PLAUSIBLE, never absurd** (rule 7a): from a category a player could really confuse; well known; same form as the correct answer. A question whose distractors can be ruled out without any knowledge needs a fix.
7. **Difficulty** (`leicht`/`mittel`/`schwer`) from the view of a German player: how well known the term AND the fact are, how close the distractors are. Guide: pv 6000+ → mostly leicht; 2000 → mittel; 600 and below → schwer. Fix only clearly wrong difficulty.
Do NOT rewrite a question just for style if it is already simple, clear, correct and fair – only real problems count.

OUTPUT: write `{IZLAZ}` (UTF-8, TAB-separated, no header, nothing else). For each question that needs a fix, 6 lines:
```
#<TAB><code><TAB><reason><TAB><short note in German or Croatian>
Q<TAB><code><TAB><typ: dazu|nicht_dazu><TAB><vrsta: cinjenica|kategorija><TAB><leicht|mittel|schwer><TAB><question>
R<TAB><correct answer><TAB><explanation>
F<TAB><distractor 1><TAB><explanation>
F<TAB><distractor 2><TAB><explanation>
F<TAB><distractor 3><TAB><explanation>
```
reason = one of: `kompliziert` (rule 1, convoluted/jargon), `apsurdno` (rule 6), `odaje` (rule 5), `dvoznačno` (rule 4), `činjenica` (rule 3), `težina` (rule 7, only difficulty wrong), `jezik` (grammar/spelling).
Explanations: one short German sentence each (why correct / why wrong).
No tabs or line breaks inside fields. Use the Write tool (if nothing needs fixing, write an empty file). Do not create, change or delete any other file.
Finally reply only: "<n checked>, <n fixed> fixed: kompliziert x, apsurdno x, odaje x, dvoznačno x, činjenica x, težina x, jezik x".
