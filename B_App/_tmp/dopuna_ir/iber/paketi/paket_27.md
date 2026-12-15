# Package 27 – long answer lists for a quiz game (Iberian Peninsula)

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
  {"question_code": "21.02.145", "question": "Nombra una flor que crezca de forma silvestre en los prados de montaña de la región (Pirineos, Cordillera Cantábrica, Picos de Europa, Sierra Nevada, Serra da Estrela, Andorra).", "note": "Debe crecer en estado silvestre en prados o pastos de montaña; no valen flores de jardín, de maceta ni de cultivo."},
  {"question_code": "21.02.70", "question": "Nombra una flor que crezca en un prado.", "note": "Vale cualquier flor silvestre o de prado de la región; no valen hierbas ni gramíneas, ni flores que solo crecen en macetas o jardines cuidados."},
  {"question_code": "21.03.70", "question": "Nombra una seta que crezca de forma silvestre en los bosques de la región y que se considere comestible.", "note": "Debe crecer en estado silvestre en bosques o montes de la región y ser comestible; no valen las setas de cultivo (champiñón, seta de ostra, shiitake) ni las venenosas."},
  {"question_code": "21.04.70", "question": "Nombra una planta que se cultiva en macetas o cajoneras en el balcón.", "note": "Debe ser una planta que se cultive en macetas, jardineras o cajones en un balcón; no valen los árboles plantados en el suelo ni las plantas de huerto de tierra."},
  {"question_code": "21.04.71", "question": "Nombra una planta de maceta que en verano se saca al balcón o a la terraza y en invierno se mete dentro de casa.", "note": "Debe ser una planta que se saque fuera en verano y se meta dentro de casa en invierno por el frío; no valen las plantas que siempre están en el exterior ni las que siempre viven dentro de casa."}
]
```
