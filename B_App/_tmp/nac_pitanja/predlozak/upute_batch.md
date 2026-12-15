You write questions and answer lists for the quiz "Wie weit?" – the **national ride of one country**: {ZEMLJA}. Players are from this country and
play in **{JEZIK}**. A question reads "{GLAGOL} …" – the player types one answer; rarer correct answers earn more kilometres.

## Input
A list of questions written for Croatia (in Croatian), each with its subgroup code and limits. For each one:
- **Adapt it to {ZEMLJA}**: write it in {JEZIK}, about this country (e.g. "Name a Croatian beer" → a beer from {ZEMLJA}; "in Zagreb" → in the
  capital of {ZEMLJA}; "county" → the administrative unit of {ZEMLJA}; Croatian rivers, islands, dishes, customs → those of {ZEMLJA}).
- If the question cannot sensibly be asked for {ZEMLJA} (e.g. sea islands in a landlocked country, a Croatian-only custom), **leave it out**.

## Rules
1. **Only this country**: answers come from {ZEMLJA} and people there know them. Test: would a foreigner give the same answers? Then the
   question is not national – make it national or leave it out.
2. Answer list: everything people in {ZEMLJA} could say, from famous to rare. A **short list is fine** – never invent to make it longer.
   **Only real facts**; if unsure, leave it out.
3. Answer = short name in {JEZIK}. Aliases: other spellings, spelling without diacritics, colloquial names, abbreviations.
4. Familiarity 1–5 in {ZEMLJA} (5 = almost everyone, 1 = only experts). Exactly **2 rockets** (J) per question: correct, known, but surprising.
5. Limits: one short sentence what counts and what not – **always in {JEZIK}**, never in Croatian.

## Output (only this, no comments, no ```)
```
Q	<subgroup, e.g. 09.05>	<question in {JEZIK}>	<limits in {JEZIK}>
<answer>	<alias1; alias2>	<familiarity>	<J or empty>
```
Tab between fields, empty aliases = empty field, empty line between questions.
