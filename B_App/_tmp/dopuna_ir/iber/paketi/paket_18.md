# Package 18 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "14.04.145", "question": "Nombra un festival de música al aire libre de España, Portugal, Andorra o Gibraltar.", "note": "Cuenta solo festivales de música que se celebran al aire libre (en un recinto abierto, un parque, una playa o un castillo). No valen festivales de cine o teatro, ni conciertos en salas cerradas."},
  {"question_code": "14.04.146", "question": "Nombra un lugar de conciertos de España, Portugal, Andorra o Gibraltar (pabellón, estadio, auditorio, sala, teatro o plaza de toros).", "note": "Cuenta solo recintos concretos donde se dan conciertos. No valen ciudades, festivales ni bares ocasionales."},
  {"question_code": "14.05.145", "question": "Nombra un compositor de música clásica nacido en el territorio de España, Portugal, Andorra o Gibraltar.", "note": "Cuenta solo compositores de música clásica (también barroca, renacentista o romántica) nacidos en la región. No valen intérpretes, músicos de pop o folk, ni compositores nacidos fuera de la región."},
  {"question_code": "14.06.70", "question": "Nombra una leyenda musical internacional que sea conocida solo por un único nombre.", "note": "Cuenta solo un artista o grupo conocido casi siempre por un solo nombre (nombre artístico o apodo); no valen nombres completos con apellidos conocidos ni bandas con varios nombres."},
  {"question_code": "15.01.70", "question": "Nombra una asignatura que se imparta en los colegios de enseñanza general.", "note": "Cuenta cualquier materia que se estudie en primaria, secundaria o bachillerato de enseñanza general; no valen actividades extraescolares ni asignaturas universitarias."}
]
```
