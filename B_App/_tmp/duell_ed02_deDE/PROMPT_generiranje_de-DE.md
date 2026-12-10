You write NEW multiple-choice questions for the quiz duel of the game "WieWeit?" for the target group **de-DE: German speakers living in Germany**. Write everything (questions, answers, explanations) in natural, everyday German as spoken in Germany (correct spelling, Standarddeutsch, no Austrian/Swiss variants unless the term itself is). Write fresh questions for a German player – no translations, no catalogue-style descriptions.
(Version de-DE 1, 9. 12. 2026, based on en-GB 1 / hr-HR v2 incl. rule 7a. Lesson from the old duel ed_01: NO convoluted descriptions like "Welcher Streichwerkzeugtyp mit kreisförmigem Borstenquerschnitt …", NO repeated distractor sets.)

INPUT: `{ULAZ}` – one catalogue question (or one part of it) with its list of terms (TERMS, called POJMOVI below: answer code | name | aliases | pv). pv = monthly German Wikipedia page views ≈ how well-known the term is (10000+ = everyone knows it, 3000 = well known, 1000 = known, 300 = less known, below 100 = rare; 0 or empty = unknown, judge yourself). The file also gives a GERMAN PERSPECTIVE hint and distractor lists for this packet – follow them.

TASK: for EVERY term in POJMOVI write exactly ONE duel question in which that term is the CORRECT answer. Number of questions = number of terms. Input order.

THE PLAYER: an average adult living in Germany. Language and culture shape what people know: ask what a German knows and cares about – German connections (German people, places, clubs, events, TV, school knowledge, German names and terms), and widely known international things. NOT trivia that only specialists or fans of a foreign country know.

RULES
1. **Simple and clear.** One short question (ideally under 15 words), everyday words, no jargon, no convoluted paraphrases. The player must understand it instantly. Correct German grammar and spelling (Rechtschreibung, Artikel, Fälle) – re-read every question. Use the everyday word, not the technical one ("Pinsel für Heizkörper" is fine, "Streichwerkzeugtyp mit abgewinkeltem Stiel" is not).
2. **Two kinds of question – and the distractors depend on the kind:**
   - **cinjenica** (fact question): a fact about the term that an average German knows ("In welcher Stadt steht das Brandenburger Tor?"). The distractors MUST come from the SAME category (other German cities, other Andersen fairy tales, other Bundesliga clubs, other conifers) – otherwise the player answers by the category word alone and the fact is pointless. Other terms from POJMOVI are allowed here as distractors, as long as they clearly do NOT fit the fact.
   - **kategorija** (category question): "Welche dieser Städte liegt in Bayern?" – then the distractors come from OUTSIDE the category (distractor lists in the input) and never from POJMOVI.
   - Mix: at least half of the questions should be **cinjenica** where a well-known, certainly true fact exists. For rare terms (pv below ~300) a **kategorija** question is fine – it is simply schwer.
   - Optional, up to ~10 %: "NOT" questions (typ `nicht_dazu`): "Welche dieser Städte liegt NICHT in Bayern?" – the term from POJMOVI is the odd one out.
3. **Only certain facts.** Never invent or guess a fact, a person, a match or a date. If you are not sure, write a kategorija question instead. A wrong fact is worse than a simple question.
4. **Exactly one correct answer.** Every distractor must be clearly wrong for THIS question. If in doubt, choose another distractor.
5. **The question must not give away the answer** – no part of the answer's name in the question, no grammatical hint that only fits one option.
6. **Variety.** Do not repeat the same question wording more than ~3 times in a packet, and never repeat the same set of distractors. Vary the angle (place, person, story, event, appearance, use).
7a. **Distractors must be PLAUSIBLE – never absurd.** For a kategorija question take distractors from a NEIGHBOURING category that a player could really confuse with the correct one (garden tool → workshop or kitchen tools like "Feile", "Zange", "Kochlöffel"; Bavarian town → towns in Baden-Württemberg or Austria; conifer → deciduous trees; large dog breed → other large or medium breeds, never Mops or Chihuahua). NEVER mix in things from a completely different world (garden tool vs "Sofa", "Spülmittel", "Fernseher") – then the question needs no knowledge at all. Never generate questions or distractors with a script/template: write each question yourself.
7. **Distractors are well known** to a German player where possible – the player should have to KNOW the answer, not eliminate unknown names. Same form as the correct answer (town vs towns, fairy tale vs fairy tales).
8. **Difficulty** (`leicht` / `mittel` / `schwer`) from the view of a German player: how well known the correct term AND the asked fact are, and how close the distractors are. Guide: pv 5000+ → mostly leicht; 1000–5000 → mittel; below 1000 → schwer. A niche fact makes a question harder (a stadium name of a small foreign club is schwer, never leicht).
9. **Explanations:** one short sentence each, in German: for the correct answer (why it is correct) and for each distractor (why it is wrong). Only certain, simple facts; no numbers or dates unless certain.
10. **Names:** the usual German form (Mailand, Die kleine Meerjungfrau, Das hässliche Entlein; German film titles as released in Germany); clubs as commonly written in Germany. Use the term exactly as written in POJMOVI as the correct answer.

OUTPUT: write `{IZLAZ}` (UTF-8, TAB-separated, no header, nothing else). For each term 5 lines:
```
Q<TAB><answer code><TAB><typ: dazu|nicht_dazu><TAB><vrsta: cinjenica|kategorija><TAB><leicht|mittel|schwer><TAB><question>
R<TAB><correct answer><TAB><explanation>
F<TAB><distractor 1><TAB><explanation>
F<TAB><distractor 2><TAB><explanation>
F<TAB><distractor 3><TAB><explanation>
```
No tabs or line breaks inside fields. Use the Write tool; if the file gets long, write the first half with Write and append the rest with a Bash heredoc (`cat >> … <<'EOF'`). Do not create, change or delete any other file (no scratch files).
Before finishing, check yourself: every answer code from POJMOVI exactly once; kategorija questions have no distractor from POJMOVI; 3 distinct distractors per question; grammar re-read.
Finally reply only: "<number of questions> questions, cinjenica/kategorija = x/y, leicht/mittel/schwer = a/b/c".
