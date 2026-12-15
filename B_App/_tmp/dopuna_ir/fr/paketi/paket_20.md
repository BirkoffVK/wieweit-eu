# Package 20 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "14.01.115", "question": "Cite un chanteur ou un groupe qui chante surtout en français.", "note": "Compte uniquement un chanteur ou un groupe qui chante majoritairement en français ; une chanson isolée dans une autre langue ne suffit pas."},
  {"question_code": "14.02.115", "question": "Cite un instrument traditionnel de la musique populaire de France, de Monaco ou de Suisse romande.", "note": "Compte uniquement un instrument traditionnel de la musique populaire d'une région de France (Corse comprise), de Monaco ou de Suisse romande ; les instruments classiques ou modernes ne comptent pas."},
  {"question_code": "14.02.71", "question": "Cite un instrument dont on joue les cordes en les pinçant.", "note": "Compte uniquement un instrument dont les cordes sont pincées avec les doigts ou un plectre ou mécaniquement pour produire le son ; un instrument à cordes frottées ou frappées ne compte pas."},
  {"question_code": "14.03.70", "question": "Cite un genre musical né aux États-Unis.", "note": "Compte uniquement un genre musical dont l'origine se situe aux États-Unis, sous-genres compris ; un artiste ou une chanson isolée ne compte pas."},
  {"question_code": "14.03.71", "question": "Cite un style musical né dans les années 1970 ou qui y a connu sa percée.", "note": "Il faut un genre musical (et non un artiste ou une chanson) né dans les années 1970 ou qui y a connu son succès décisif ; les genres apparus avant (jazz, rock'n'roll, chanson) ou après les années 1980 (techno, par exemple) ne comptent pas."}
]
```
