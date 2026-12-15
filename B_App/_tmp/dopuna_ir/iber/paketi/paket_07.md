# Package 07 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "07.02.71", "question": "Nombra una prueba o exploración médica que se puede hacerse en la consulta o en el hospital.", "note": "Vale cualquier prueba diagnóstica, análisis o exploración que se hace en consulta o en un hospital; no vale una enfermedad, un medicamento ni una especialidad."},
  {"question_code": "07.03.70", "question": "Nombra un oficio artesanal que trabaja sobre todo con madera.", "note": "Vale un oficio artesanal o profesión cuyo material principal es la madera; no vale un producto de madera, una herramienta ni una empresa."},
  {"question_code": "07.03.71", "question": "Nombra un oficio artesanal que trabaja sobre todo con metal.", "note": "Vale un oficio artesanal o profesión cuyo material principal es el metal; no vale un producto metálico, una máquina ni una empresa."},
  {"question_code": "07.04.70", "question": "Nombra una administración u organismo público donde se hacen trámites oficiales.", "note": "Vale cualquier organismo público de España, Portugal, Andorra o Gibraltar donde se gestionen trámites oficiales; no valen bancos, notarías privadas ni empresas."},
  {"question_code": "07.05.70", "question": "Nombra una profesión cuyo trabajo principal sea el dinero, las cuentas o las facturas.", "note": "Vale cualquier profesión cuya tarea principal sean el dinero, las cuentas, los números o las facturas; no valen oficios donde el dinero es solo un detalle."}
]
```
