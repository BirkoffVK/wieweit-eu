# Package 03 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "04.04.145", "question": "Nombra una sierra o cordillera de media montaña del territorio.", "note": "Debe ser una sierra, macizo o cordillera de media montaña de España, Portugal, Andorra o Gibraltar con cumbres por debajo de unos 2.500 m; no valen los Pirineos, los Picos de Europa, Sierra Nevada, Gredos ni el Teide."},
  {"question_code": "04.04.146", "question": "Nombra un árbol que crezca en los bosques de España, Portugal, Andorra o Gibraltar.", "note": "Debe ser un árbol que crezca de forma natural o habitual en bosques de estas tierras o sus islas; no valen arbustos ni árboles que solo se planten en jardines o parques urbanos."},
  {"question_code": "04.05.70", "question": "Nombra un animal salvaje que vive en un parque nacional de la región.", "note": "Debe ser un animal que vive en libertad en un parque nacional o natural de España, Portugal o Andorra, o en la reserva natural de Gibraltar; no valen animales domésticos, de granja ni de zoológico."},
  {"question_code": "05.01.70", "question": "Nombra un objeto que conviene llevar en el equipaje cuando llueve.", "note": "Debe ser un objeto que protege de la lluvia (ropa o accesorio impermeable, paraguas o similar); no valen prendas normales ni objetos sin función contra la lluvia."},
  {"question_code": "05.02.145", "question": "Nombra un país fuera de la región que mucha gente de España, Portugal, Andorra o Gibraltar visita de vacaciones.", "note": "Debe ser un país soberano fuera de España, Portugal, Andorra y Gibraltar; no valen regiones, islas o territorios de la propia región."}
]
```
