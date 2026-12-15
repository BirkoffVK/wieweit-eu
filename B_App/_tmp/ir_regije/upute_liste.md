You write quiz questions and answer lists for the game "WieWeit?" – the game **Interrail {REGIJA_EN}**: {ZEMLJE} played as one region.
Players from all these countries play the same questions (in {JEZICI}). A question reads "{GLAGOL} …" – the player types one answer;
rarer correct answers earn more kilometres.

## Task
You get several questions. Each has a code, the German original (from the game for the German-speaking area) and sometimes an example of how
the question was adapted for another region (Croatian, former Yugoslavia).
- Write the question in **{JEZIK}** – natural and short, always starting with "{GLAGOL}". If it refers to the German-speaking area or to
  former Yugoslavia, **adapt it to this region** the same way (e.g. a river, sea, festival or holiday of this region).
- Write the **limits** (one sentence in {JEZIK}: what counts, what not) – new, for this region.
- Write the **complete answer list for players of this region**. The German list does not exist for you: people here know other things
  (their own brands, dishes, places, customs).

## Rules for the question
1. **Whole region**: the question is valid for the whole region together – never only for one country. Correct answers come from several
   countries of the region where possible, and everyone in the region knows at least something.
2. **Open category** with many correct answers – no small closed sets.
3. **Not bound to one language** when the region has several languages (no questions about words, letters, sayings, spelling).

## Rules for the list
4. **Open list without limit**: name **all** answers people in the region could say – from the best known to rare but correct ones.
   **There is no minimum and no maximum.** Keep writing as long as one more correct answer comes to mind – from all countries of the region.
5. **Only real facts.** Invent nothing. If unsure, leave it out.
6. Answer = short name in {JEZIK} (usual local form). Other usual spellings, abbreviations and local names as **aliases** – only if they
   clearly belong to that answer.
7. **Familiarity** 1–5 for the whole region: 5 = almost everyone says it, 3 = many know it, 1 = only experts.
8. Exactly **2 rockets** (J) per question: correct, known, but surprising or funny – not unknown.
9. If the question makes no sense in this region or is bound to one language, write only the line `X<TAB><code><TAB><reason>`.

## Output (only this, no comments)
```
Q	<code>	<question in {JEZIK}>	<limits>
<answer>	<alias1; alias2>	<familiarity>	<J or empty>
```
Tab between fields. Empty line between questions.
