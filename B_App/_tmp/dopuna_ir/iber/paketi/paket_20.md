# Package 20 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "15.05.70", "question": "Nombra un relleno o untable que se suele poner en un bocadillo para la merienda.", "note": "Vale cualquier embutido, queso, untable o relleno típico de un bocadillo o pan de merienda; no valen bebidas, fruta ni bollería."},
  {"question_code": "15.05.71", "question": "Nombra un juego que se juega en el recreo en el patio del colegio.", "note": "Cuenta cualquier juego que se practique en el recreo o el patio de un colegio de la región; no cuentan los deportes de club ni los juegos de ordenador o de mesa."},
  {"question_code": "15.06.145", "question": "Nombra una golosina de tu infancia (años 70 a 2000) que se vendiera en al menos dos de los países de la región (España, Portugal, Andorra o Gibraltar).", "note": "Cuenta solo golosinas o chicles que se vendieran en la infancia de los años 70 a 2000 y en al menos dos países de la región; no cuentan los dulces caseros ni las marcas que solo se vendieron en un país."},
  {"question_code": "16.02.70", "question": "Nombra una aplicación o plataforma en la que se publican fotos o vídeos.", "note": "Cuenta cualquier app o web en la que los usuarios suben y publican fotos o vídeos para otras personas; no cuentan los programas de edición ni los servicios que solo guardan archivos de forma privada."},
  {"question_code": "16.02.71", "question": "Nombra un servicio con el que se pueden hacer videollamadas.", "note": "Cuenta cualquier aplicación o servicio con el que se puedan hacer videollamadas; no cuentan los aparatos (móvil, ordenador) ni las funciones genéricas como \"videollamada\"."}
]
```
