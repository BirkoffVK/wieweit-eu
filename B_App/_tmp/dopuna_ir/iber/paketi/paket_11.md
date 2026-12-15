# Package 11 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "09.05.145", "question": "Nombra una variedad de café o una forma de prepararlo que se pueda pedir en un café de España, Portugal, Andorra o Gibraltar.", "note": "Cuenta cualquier café preparado o pedido en un bar o cafetería de la región; no vale solo «café» ni bebidas que no sean café, como el té o el chocolate."},
  {"question_code": "09.05.146", "question": "Nombra una marca de cerveza que se fabrique en España, Portugal, Andorra o Gibraltar.", "note": "Cuenta cualquier marca de cerveza fabricada en la región; no valen los tipos de cerveza como «lager» o «rubia» ni las marcas extranjeras fabricadas fuera de la región."},
  {"question_code": "09.06.145", "question": "Nombra un dulce o bollo que se conozca en al menos dos países de la región.", "note": "Cuenta cualquier dulce, bollo o bollería con nombre propio que se conozca en al menos dos países de la región (España, Portugal, Andorra); no cuentan términos genéricos como bollería, pastel, bizcocho o dulce."},
  {"question_code": "09.06.146", "question": "Nombra una chocolatina o tableta de chocolate de marca que se venda en al menos dos países de la región.", "note": "Cuenta cualquier barrita o tableta de chocolate con nombre de marca que se venda en al menos dos países de la región (España, Portugal, Andorra, Gibraltar); no cuentan bombones, praliné ni chocolate sin marca."},
  {"question_code": "10.01.70", "question": "Nombra un mando del interior de un coche con el que el conductor o el acompañante active o ajuste algo.", "note": "Cuenta cualquier mando, palanca, botón o interruptor del habitáculo que se acciona o ajusta; no cuentan piezas sin función de mando como el volante, los pedales o los asientos."}
]
```
