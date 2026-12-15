# Package 02 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "03.02.145", "question": "Nombra un tipo o nombre de tren de viajeros que circule en España o Portugal.", "note": "Solo servicios ferroviarios de viajeros; no vale nombrar estaciones, empresas ni metros."},
  {"question_code": "03.04.145", "question": "Nombra un aeropuerto de la región desde el que salen vuelos comerciales regulares.", "note": "Cuenta cualquier aeropuerto de España, Portugal, Baleares, Canarias, Azores, Madeira o Gibraltar con vuelos comerciales regulares. No cuentan los helipuertos, los aeródromos privados ni los aeropuertos militares sin vuelos regulares."},
  {"question_code": "03.06.145", "question": "Nombra una ciudad o localidad de la región que tenga puerto, ya sea marítimo o fluvial.", "note": "Cuentan ciudades y localidades de España, Portugal o Gibraltar con puerto marítimo o fluvial en uso (comercial, pesquero o deportivo). No cuentan países, regiones ni Andorra, que no tiene costa ni puerto."},
  {"question_code": "03.06.146", "question": "Nombra un puente famoso de la región, sobre un río, un estuario o el mar.", "note": "Cuentan puentes concretos (carreteras, ferrocarriles o peatonales) de España, Portugal o Gibraltar que cruzan un río, un estuario o el mar. No cuentan acueductos, viaductos sin cruzar agua, pasarelas de parques ni puentes de Andorra, que no los tiene famosos."},
  {"question_code": "04.03.145", "question": "Nombra una isla que no esté unida al continente por puente ni dique.", "note": "Debe ser una isla de España, Portugal (incluidos Azores y Madeira), Canarias o Baleares a la que no se llegue por puente, dique ni paso fijo; no valen las islas unidas al continente por puente, como la Isla de Arousa."}
]
```
