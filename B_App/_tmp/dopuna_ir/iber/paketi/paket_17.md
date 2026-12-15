# Package 17 – long answer lists for a quiz game (Iberian Peninsula)

You are helping with a daily word quiz played in **Spain, Portugal, Andorra and Gibraltar**. Each question asks the player to **name one thing**
(e.g. "Nombra una verdura"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Spanish (Spain)**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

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
  {"question_code": "14.01.145", "question": "Nombra un/a cantante o grupo de la región que cante sobre todo en una lengua regional (catalán, valenciano, gallego, euskera, asturiano, mirandés u otra).", "note": "Vale si canta sobre todo en una lengua regional de la región; no vale si canta casi siempre en castellano o portugués, ni si solo ha hecho alguna canción en esas lenguas."},
  {"question_code": "14.02.145", "question": "Nombra un instrumento tradicional de la música popular de la región ibérica (España, Portugal, Andorra y Gibraltar).", "note": "Vale cualquier instrumento de la música popular o folclórica tradicional de la región; no vale un instrumento de uso solo clásico o moderno (p. ej., piano, guitarra eléctrica o batería)."},
  {"question_code": "14.02.71", "question": "Nombra un instrumento en el que las cuerdas se pulsan o puntean con los dedos o con una púa.", "note": "Vale cualquier instrumento de cuerda que se toque pulsando o puntenado las cuerdas; no vale un instrumento de cuerda que se toque frotando con arco ni uno de teclado o percusión."},
  {"question_code": "14.03.70", "question": "Nombra un género musical cuyo origen está en Estados Unidos.", "note": "Vale cualquier género musical que se originó en Estados Unidos; no vale un género cuyo origen esté en otro país (p. ej., reggae, flamenco, salsa de origen debatido o heavy metal)."},
  {"question_code": "14.03.71", "question": "Nombra un estilo musical que surgiera en los años 70 o que allí alcanzara su gran éxito.", "note": "No vale un artista, un grupo o una canción concreta. No vale \"rock\" o \"pop\" sin un subgénero, porque son anteriores a los años 70."}
]
```
