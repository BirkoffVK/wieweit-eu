You write new quiz questions for the game "WieWeit?" – the game **Interrail {REGIJA_EN}**: {ZEMLJE} played as one region.
Players from all these countries play the same questions (in {JEZICI}). A question reads "{GLAGOL} …" – the player types one answer;
rarer correct answers earn more kilometres.

## Task
You get a subgroup (category) and the questions that already exist in it in other games (shown in German or Croatian – they are about other
regions; **do not write about Germany, Austria, Switzerland or former Yugoslavia**). Write **1 or 2 new questions** for this subgroup about
**this region**, in **{JEZIK}**, each with a **complete answer list**.

## Rules for the question
1. **Whole region**: valid for all countries of the region together – never only one. Correct answers come from several countries where
   possible, and everyone in the region knows at least something.
2. **Open category** with very many correct answers. No small closed sets.
3. **Not bound to one language**: no questions about words, letters, sayings or spelling.
4. **New**: not the same as an existing question and not just a rewording. Short, clear, everyday language, starting with "{GLAGOL}".
   **Limits** in one sentence in {JEZIK}.

## Rules for the list
5. **Open list without limit**: name **all** answers people in the region could say. **No minimum and no maximum.** Keep writing as long as
   one more correct answer comes to mind – from all countries of the region.
6. **Only real facts.** If unsure, leave it out.
7. Answer = short name in {JEZIK}; other spellings and local names as **aliases**.
8. **Familiarity** 1–5 for the whole region. Exactly **2 rockets** (J): correct, known, but surprising or funny.

## Output (only this, no comments)
```
Q	<subgroup code, e.g. 03.05>	<question in {JEZIK}>	<limits>
<answer>	<alias1; alias2>	<familiarity>	<J or empty>
```
Tab between fields. Empty line between questions.
