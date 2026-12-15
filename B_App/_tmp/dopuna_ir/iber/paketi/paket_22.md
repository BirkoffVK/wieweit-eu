# Package 22 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "16.06.70", "question": "Nombra un aparato de tu casa o piso que se pueda manejar a distancia por WiFi o con una aplicación.", "note": "Cuenta cualquier aparato doméstico que se pueda controlar desde el móvil o por WiFi, también con asistente de voz; no cuentan el móvil, el ordenador ni la consola."},
  {"question_code": "17.01.145", "question": "Nombra una comida o bebida típica de las fiestas navideñas (Navidad, Nochevieja o Reyes) que se puede comprar en mercadillos o se toma en España, Portugal, Andorra o Gibraltar.", "note": "Cuentan comidas y bebidas típicas de Navidad, Nochevieja o Reyes, ya sea en puestos de mercadillo o en la mesa; no cuentan platos que se comen todo el año, como la paella, el pan o el agua."},
  {"question_code": "17.01.71", "question": "Nombra una figura o símbolo de la temporada navideña previa a Navidad (Adviento y días hasta el 24 de diciembre) que exista en España o Portugal.", "note": "Vale cualquier figura o símbolo de esa temporada en España o Portugal; no valen los Reyes Magos ni otras tradiciones del 6 de enero, ni las palabras genéricas \"Adviento\" o \"Navidad\"."},
  {"question_code": "17.02.145", "question": "Nombra una localidad de España, Portugal o Canarias, Azores o Madeira conocida por su carnaval o sus máscaras.", "note": "Vale solo el nombre de una localidad con carnaval o máscaras conocidas; no vale solo \"Carnaval\", ni un país o una región entera."},
  {"question_code": "17.05.70", "question": "Nombra algo típico de la Nochevieja en España o Portugal (costumbre, comida, bebida o ritual). Sin lugares ni personas.", "note": "Vale cualquier costumbre, comida, bebida o ritual asociado a la noche del 31 de diciembre en España o Portugal; no valen las palabras genéricas \"Nochevieja\" o \"Año Nuevo\", ni lugares o personas."}
]
```
