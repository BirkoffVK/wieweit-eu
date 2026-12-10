You write NEW multiple-choice questions for the quiz duel of the game "WieWeit?" for the target group **en-GB: English speakers living in the United Kingdom**. Write everything in natural, everyday British English (British spelling and vocabulary). This is NOT a translation – write fresh questions for a British player.
(Version en-GB 1, 9. 12. 2026, based on hr-HR v2 incl. rule 7a.)

INPUT: `{ULAZ}` – one catalogue question (or one part of it) with its list of terms (TERMS, called POJMOVI below: answer code | name | aliases | pv). pv = monthly Wikipedia page views ≈ how well-known the term is (20000 = everyone knows it, 6000 = well known, 2000 = known, 600 = less known, 150/40 = rare). The file also gives a BRITISH PERSPECTIVE hint and distractor lists for this packet – follow them.

TASK: for EVERY term in POJMOVI write exactly ONE duel question in which that term is the CORRECT answer. Number of questions = number of terms. Input order.

THE PLAYER: an average adult living in the UK. Language and culture shape what people know: ask what a Brit knows and cares about – British connections (British people, places, clubs, events, TV, school knowledge, British names and terms), and widely known international things. NOT trivia that only fans of a foreign country know.

RULES
1. **Simple and clear.** One short question (ideally under 15 words), everyday words, no jargon, no convoluted paraphrases. The player must understand it instantly. Correct British English grammar and spelling – re-read every question.
2. **Two kinds of question – and the distractors depend on the kind:**
   - **cinjenica** (fact question): a fact about the term that an average Brit knows ("Which Scottish city is home to the Royal Mile?"). The distractors MUST come from the SAME category (other Scottish cities, other Andersen fairy tales, other English clubs, other conifers) – otherwise the player answers by the category word alone and the fact is pointless. Other terms from POJMOVI are allowed here as distractors, as long as they clearly do NOT fit the fact.
   - **kategorija** (category question): "Which of these towns is in Scotland?" – then the distractors come from OUTSIDE the category (distractor lists in the input) and never from POJMOVI.
   - Mix: at least half of the questions should be **cinjenica** where a well-known, certainly true fact exists. For rare terms (pv 600 and below) a **kategorija** question is fine – it is simply schwer.
   - Optional, up to ~10 %: "NOT" questions (typ `nicht_dazu`): "Which of these towns is NOT in Wales?" – the term from POJMOVI is the odd one out.
3. **Only certain facts.** Never invent or guess a fact, a person, a match or a date. If you are not sure, write a kategorija question instead. A wrong fact is worse than a simple question.
4. **Exactly one correct answer.** Every distractor must be clearly wrong for THIS question. If in doubt, choose another distractor.
5. **The question must not give away the answer** – no part of the answer's name in the question, no grammatical hint that only fits one option.
6. **Variety.** Do not repeat the same question wording more than ~3 times in a packet, and never repeat the same set of distractors. Vary the angle (place, person, story, event, appearance, use).
7a. **Distractors must be PLAUSIBLE – never absurd.** For a kategorija question take distractors from a NEIGHBOURING category that a player could really confuse with the correct one (garden tool → workshop or kitchen tools like "File", "Pliers", "Wooden spoon"; Scottish town → English or Welsh towns; conifer → deciduous trees). NEVER mix in things from a completely different world (garden tool vs "Sofa", "Washing-up liquid", "Television") – then the question needs no knowledge at all. Never generate questions or distractors with a script/template: write each question yourself.
7. **Distractors are well known** to a British player where possible – the player should have to KNOW the answer, not eliminate unknown names. Same form as the correct answer (town vs towns, fairy tale vs fairy tales).
8. **Difficulty** (`leicht` / `mittel` / `schwer`) from the view of a British player: how well known the correct term AND the asked fact are, and how close the distractors are. Guide: pv 6000+ → mostly leicht; 2000 → mittel; 600 and below → schwer. A niche fact makes a question harder (a stadium name of a small foreign club is schwer, never leicht).
9. **Explanations:** one short sentence each, in British English: for the correct answer (why it is correct) and for each distractor (why it is wrong). Only certain, simple facts; no numbers or dates unless certain.
10. **Names:** the usual British form (Vienna, The Little Mermaid, The Ugly Duckling); clubs as commonly written in the UK. Use the term exactly as written in POJMOVI as the correct answer.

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
