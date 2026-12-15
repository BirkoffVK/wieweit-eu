# Package 15 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "12.05.71", "question": "Nombra un bolso o un accesorio parecido que se lleve sobre todo en la mano.", "note": "Vale cualquier bolso, cartera de mano, maletín o bolsa que se lleve principalmente en la mano o colgado del brazo; no valen mochilas, bolsos de bandolera ni la cartera-monedero de bolsillo."},
  {"question_code": "12.06.145", "question": "Nombra una prenda para la cabeza que la gente lleve a diario o en su tiempo libre.", "note": "Vale cualquier prenda para la cabeza usada en la vida cotidiana o en el ocio, como gorra, gorro, sombrero, boina, visera, pañuelo o casco de bici; no valen coronas, mitras ni tocados de uso exclusivamente ceremonial."},
  {"question_code": "13.01.145", "question": "Nombra una ciudad de España o Portugal en la que se ambiente una novela, serie o película de crimen o policía.", "note": "Solo ciudades reales de España, Portugal, Gibraltar o las Islas Canarias y Baleares donde se desarrollen historias policiacas conocidas."},
  {"question_code": "13.01.146", "question": "Nombra una autora o un autor de novela negra, policiaca o de intriga criminal que sea de España, Portugal, Andorra o Gibraltar, o que viva allí.", "note": "Vale cualquier escritor o escritora de novela criminal, negra o policiaca, de cualquiera de estos territorios, en cualquier idioma; no valen autores de otros géneros que no tengan una obra de crimen y misterio reconocible."},
  {"question_code": "13.02.145", "question": "Nombra un autor o una autora de libros infantiles nacido o que haya vivido en España, Portugal, Andorra o Gibraltar.", "note": "Cuenta cualquier autor o autora de libros infantiles o juveniles que haya nacido o vivido en España, Portugal, Andorra o Gibraltar, en la lengua que sea; no cuentan los que solo escriben para adultos."}
]
```
