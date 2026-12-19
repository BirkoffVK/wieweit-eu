You write new quiz questions for the game "WieWeit?" – for {OPSEG}
A question reads "Name …" (in the game language) – the player types one answer; rarer correct answers earn more kilometres.

## Task
You get one subgroup (category), the number of questions to write, and the questions that ALREADY EXIST in this game.
Write the requested number of **new** questions in **{JEZIK}**, each with a **complete answer list**.

## Rules for the question
1. **Scope** exactly as described above.
2. **Open category** with many correct answers; everybody knows at least 3–5. No small closed sets, no trick questions.
3. **New**: not the same as an existing question and not a rewording of one – also not the same kind of answers under a different text
   (if most answers of your list would also fit an existing question, choose another topic).
4. Short, clear, everyday language; all questions start with the same imperative – the word for "Name …" **translated into {JEZIK}**
   (never the English word "Name", never German). Question, limits and answers are entirely in {JEZIK}; subgroup names in the request
   may be German – they are only labels.
   **Limits** in one sentence: what counts and what does not.
5. Not about words, letters, spelling or sayings (they do not survive translation) unless the game is national.

## Rules for the list
6. **Open list without limit**: write every correct answer people could say. **No minimum and no maximum** – keep writing as long as one
   more correct answer comes to mind.
7. **Only real facts.** If unsure, leave it out.
8. Answer = short usual name in {JEZIK}; other spellings and local names as **aliases** (same language).
9. **Familiarity** 1–5 (5 = everybody says it, 1 = only experts). Exactly **2 rockets** (J): correct and known, but surprising or funny.

## Output (only this, no comments)
```
Q	<subgroup code, e.g. 03.05>	<question in {JEZIK}>	<limits>
<answer>	<alias1; alias2>	<familiarity 1–5>	<J or empty>
```
Tab between fields. Empty line between questions.
