# Package 21 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "14.04.115", "question": "Cite un festival de musique en plein air en France ou en Suisse romande.", "note": "Il faut un festival ou un événement musical qui se déroule en plein air (scène extérieure, parc, plage, arène) ; les concerts en salle fermée, les festivals de théâtre ou de cinéma et les festivals d'opéra en salle ne comptent pas."},
  {"question_code": "14.04.116", "question": "Cite une salle, un stade, un théâtre ou un auditorium où l'on donne des concerts en France, à Monaco ou en Suisse romande.", "note": "Il faut un lieu précis (salle, stade, théâtre, auditorium) où des concerts ont lieu ou ont eu lieu ; une ville, un festival ou une scène de rue ne comptent pas."},
  {"question_code": "14.05.115", "question": "Cite un compositeur de musique classique né en France, à Monaco ou en Suisse romande.", "note": "Il faut un compositeur de musique classique ou savante né en France, à Monaco ou en Suisse romande ; un compositeur né ailleurs, même s'il a vécu ou travaillé en France, ne compte pas."},
  {"question_code": "14.06.70", "question": "Cite une légende de la musique internationale connue sous un seul nom.", "note": "Ne comptent que les artistes solo connus uniquement par un prénom ou un nom de scène ; les groupes et les artistes connus sous leur nom complet ne comptent pas."},
  {"question_code": "15.01.70", "question": "Cite une matière scolaire enseignée dans les écoles, collèges ou lycées.", "note": "Ne comptent que les matières qui figurent dans l'enseignement scolaire ; les activités extrascolaires, la récréation et les sorties ne comptent pas."}
]
```
