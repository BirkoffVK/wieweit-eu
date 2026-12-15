# Package 31 – long answer lists for a quiz game (Iberian Peninsula)

You are helping with a daily word quiz played in **Spain, Portugal, Andorra and Gibraltar**. Each question asks the player to **name one thing**
(e.g. "Nombra una verdura"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Spanish (Spain)**. Below are 4 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (Spain, Portugal, Andorra and Gibraltar) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional Spanish word for the same thing** (e.g. judía verde / habichuela), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Spanish (Spain)** (standard spelling with accents and ñ); everyday wording; names short (as a player would type them).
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
    ["Berenjena"],
    ["Calabacín"],
    ["Judía verde", "Habichuela"]
  ]
}
```

## Questions

```json
[
  {"question_code": "23.04.145", "question": "Nombra un monarca (rey, reina, emperador, califa, conde o príncipe) que gobernó en el territorio actual de España, Portugal, Andorra o Gibraltar.", "note": "Debe haber gobernado sobre ese territorio, también como emperador romano, califa o príncipe de Andorra. No vale un gobernante que solo reinó fuera de la región ni un regente sin título de monarca."},
  {"question_code": "23.04.146", "question": "Nombra una mujer histórica que vivió o actuó en el territorio actual de España, Portugal, Andorra o Gibraltar.", "note": "Debe ser una mujer real y ya fallecida, no ficticia ni mitológica, que vivió o actuó en ese territorio, aunque hubiera nacido fuera. No vale una mujer viva ni un personaje de ficción."},
  {"question_code": "24.04.145", "question": "Nombra una lengua que se hable de forma habitual en España, Portugal, Andorra o Gibraltar.", "note": "Solo lenguas con nombre propio, no dialectos sueltos ni lenguajes de programación."},
  {"question_code": "24.05.145", "question": "Nombra una lengua emparentada con el alemán.", "note": "Debe pertenecer a la familia de lenguas germánicas, en vivo o extinta. No vale el propio alemán ni lenguas románicas como el español, el catalán o el portugués."}
]
```
