# Package 27 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "18.03.115", "question": "Cite un stade de football de France, de Monaco ou de Suisse romande qui porte le nom d'une entreprise ou d'une marque.", "note": "Le stade doit porter, dans son nom officiel ou couramment utilisé, le nom d'une entreprise ou d'une marque ; les noms de personnes, de lieux ou de quartiers ne comptent pas."},
  {"question_code": "18.04.115", "question": "Cite un joueur qui a disputé au moins un match pour la France ou la Suisse lors d'une phase finale de Coupe du monde.", "note": "Compte tout joueur ayant joué au moins une minute lors d'une phase finale de Coupe du monde pour la France ou la Suisse ; les matchs de qualification et les autres compétitions ne comptent pas."},
  {"question_code": "19.01.70", "question": "Cite un sport olympique d'été qui se joue avec un ballon ou une balle.", "note": "Seuls les sports d'été du programme olympique qui se jouent avec un ballon ou une balle comptent ; les sports d'hiver et les sports non olympiques ne comptent pas."},
  {"question_code": "19.02.115", "question": "Cite un sport d'hiver que l'on pratique avec des skis aux pieds.", "note": "Seuls les sports d'hiver pratiqués avec des skis aux pieds comptent ; le snowboard, le patinage, la luge et le curling ne comptent pas."},
  {"question_code": "19.02.70", "question": "Cite un sport d'hiver que l'on pratique sur la glace.", "note": "Seuls les sports d'hiver qui se pratiquent sur une surface de glace (patinoire ou piste glacée) comptent ; le ski, le biathlon et le snowboard ne comptent pas."}
]
```
