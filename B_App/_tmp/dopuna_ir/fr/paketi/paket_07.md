# Package 07 – long answer lists for a quiz game (France and Monaco)

You are helping with a daily word quiz played in **France and Monaco**. Each question asks the player to **name one thing**
(e.g. "Cite un légume"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **French**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (France and Monaco) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional French word for the same thing** (e.g. pomme de terre / patate), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in French** (standard spelling with accents); everyday wording; names short (as a player would type them).
- Only answers that fit the question and its `note`. No jokes, no invented items. If you are not sure something exists or is correct, leave it out.
- No duplicates within a question.
- Do not change the question.

## Output

**One question per reply.** Answer the first question now; when I write "continue", answer the next one. If one question
does not fit into one reply, stop at the end of a line and I will write "continue" – then go on with the same question
(same `question_code`, only new answers, no repeats).

Each reply is **one ```json block only**, compact – one answer per line, the name first, then its aliases:

```json
{
  "question_code": "08.01.70",
  "answers": [
    ["Aubergine"],
    ["Courgette"],
    ["Pomme de terre", "Patate"]
  ]
}
```

## Questions

```json
[
  {"question_code": "06.01.70", "question": "Cite un outil avec lequel on mesure des longueurs, des distances ou des angles.", "note": "Il faut un instrument de mesure ou un outil conçu pour mesurer une longueur, une distance ou un angle ; la chose mesurée elle-même ne compte pas."},
  {"question_code": "06.01.71", "question": "Cite un outil avec lequel on visse ou dévisse une vis.", "note": "Il faut un outil conçu pour visser ou dévisser ; les vis elles-mêmes ne comptent pas ; les clés pour écrous et boulons comptent aussi."},
  {"question_code": "06.02.70", "question": "Cite une marque d'outillage électroportatif.", "note": "Seules les marques d'outils électriques ou sur batterie (perceuses, scies, meuleuses, etc.) comptent, pas les marques de voitures, d'électroménager ou d'outils à main sans moteur."},
  {"question_code": "06.02.71", "question": "Cite une machine électrique ou sur batterie utilisée dans le jardin.", "note": "Seules les machines de jardinage fonctionnant à l'électricité ou sur batterie comptent, pas les machines thermiques (à essence) ni les outils de bricolage d'intérieur."},
  {"question_code": "06.03.70", "question": "Cite une matière première naturelle issue de la terre ou de la roche utilisée dans la construction.", "note": "Seuls les matériaux naturels extraits du sol ou de la roche comptent, pas les matériaux fabriqués ou transformés comme le ciment, le béton, le verre ou la brique cuite."}
]
```
