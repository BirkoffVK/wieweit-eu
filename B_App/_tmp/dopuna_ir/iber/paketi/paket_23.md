# Package 23 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "17.05.71", "question": "Nombra una costumbre o ritual que pueda darse en una boda en España, Portugal, Andorra o Gibraltar.", "note": "Solo cuentan costumbres o rituales de la boda; no cuentan comidas, lugares ni personas (novios, padrinos, curas)."},
  {"question_code": "17.06.70", "question": "Nombra un alimento o plato que se come típicamente en otoño en España, Portugal, Andorra o Gibraltar.", "note": "Solo cuentan alimentos o platos asociados especialmente al otoño; no cuentan bebidas genéricas, ni platos que se toman todo el año sin relación con la estación."},
  {"question_code": "18.02.145", "question": "Nombra un club de fútbol de España o Portugal que juegue o haya jugado en segunda o tercera división de su país.", "note": "Solo cuentan clubes que hayan jugado en Segunda, Segunda B, Liga Portugal 2 o Liga 3 de España o Portugal; no cuentan equipos que solo han jugado en primera ni filiales."},
  {"question_code": "18.04.145", "question": "Nombra un jugador que haya disputado al menos un partido en una fase final del Mundial con España o con Portugal.", "note": "Cuenta solo si el jugador disputó al menos un minuto de un partido de una fase final del Mundial con la selección de España o de Portugal; no valen los convocados que no jugaron, los partidos de clasificación ni los entrenadores."},
  {"question_code": "19.01.70", "question": "Nombra un deporte olímpico de verano que se juega con balón, pelota o bola.", "note": "Debe ser un deporte olímpico de verano que se juega con balón, pelota o bola; no valen los deportes de invierno ni el bádminton, que se juega con volante."}
]
```
