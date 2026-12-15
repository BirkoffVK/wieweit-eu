# Package 14 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "11.06.70", "question": "Nombra una planta de la que se obtengan sustancias para cremas, jabones, champús o aceites de baño.", "note": "Cuenta cualquier planta de la que se extraigan aceites, extractos, aguas o resinas usados en cosméticos o productos de baño. No cuentan ingredientes sintéticos ni de origen animal."},
  {"question_code": "12.01.70", "question": "Nombra un tejido o material con el que se fabrica la ropa de abrigo para el invierno.", "note": "Vale cualquier tela o material de ropa de abrigo; no vale una prenda concreta (abrigo, jersey, bufanda) ni un tipo de calzado."},
  {"question_code": "12.03.145", "question": "Nombra un tipo de zapato o de bota que se lleve en la región de España, Portugal, Andorra o Gibraltar.", "note": "Vale cualquier tipo de calzado o bota; no vale una marca concreta ni un material (cuero, goma, tela)."},
  {"question_code": "12.04.70", "question": "Nombra un material o tejido con el que se fabrica la ropa.", "note": "Vale cualquier fibra, tela o material usado para hacer prendas; no vale una prenda concreta ni una marca."},
  {"question_code": "12.05.70", "question": "Nombra una joya que se lleva alrededor del cuello.", "note": "Vale cualquier joya o colgante que se lleve en el cuello (collar, cadena, colgante, medalla); no vale un pañuelo, una corbata ni un pendiente."}
]
```
