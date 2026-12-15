# Package 28 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "19.03.70", "question": "Cite un appareil d'entraînement utilisé en salle de sport ou à la maison.", "note": "Un seul appareil ou accessoire de fitness ou de musculation par réponse ; les activités sans matériel (course à pied, natation, yoga) ne comptent pas."},
  {"question_code": "19.05.70", "question": "Cite un sport de balle qui se joue avec une raquette, une crosse ou un bâton.", "note": "Le sport doit se jouer avec une balle et non un palet, et l'équipement doit être une raquette, une crosse ou un bâton ; le hockey sur glace (palet) et le badminton (volant) ne comptent pas."},
  {"question_code": "19.06.115", "question": "Cite un pilote de Formule 1, de rallye ou de moto né en France, à Monaco ou en Suisse romande.", "note": "Un pilote par réponse ; le lieu de naissance doit se trouver en France, à Monaco ou en Suisse romande."},
  {"question_code": "19.06.116", "question": "Cite une épreuve cycliste disputée en France ou en Suisse romande.", "note": "Une course ou une épreuve par réponse ; organisée en France ou en Suisse romande."},
  {"question_code": "20.01.70", "question": "Cite un animal sauvage indigène de France ou de Suisse qui est surtout actif la nuit.", "note": "Seuls les animaux sauvages indigènes comptent et doivent être surtout nocturnes ; les animaux domestiques et les espèces introduites comme le ragondin ou le raton laveur ne comptent pas."}
]
```
