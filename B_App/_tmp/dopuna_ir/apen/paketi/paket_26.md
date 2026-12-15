# Package 26 – long answer lists for a quiz game (Italy and Malta)

You are helping with a daily word quiz played in **Italy, San Marino, Vatican City and Malta**. Each question asks the player to **name one thing**
(e.g. "Nomina una verdura"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Italian**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (Italy, San Marino, Vatican City and Malta) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional Italian word for the same thing** (e.g. anguria / cocomero), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Italian** (standard spelling with accents); everyday wording; names short (as a player would type them).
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
    ["Melanzana"],
    ["Zucchina", "Zucchino"],
    ["Anguria", "Cocomero"]
  ]
}
```

## Questions

```json
[
  {"question_code": "19.05.70", "question": "Cita uno sport con la palla in cui si colpisce la palla con una racchetta, una mazza o un bastone.", "note": "Conta solo uno sport in cui si gioca con la palla e si usa una racchetta, una mazza o un bastone; sport senza racchetta o mazza (calcio, pallavolo, pallacanestro) non contano."},
  {"question_code": "19.06.130", "question": "Cita una marca italiana di motociclette o scooter.", "note": "Solo marchi di moto o scooter costruiti o fondati in Italia, un nome per risposta."},
  {"question_code": "19.06.131", "question": "Cita una corsa ciclistica su strada che si disputa in Italia.", "note": "Solo gare su strada, non cronometro o pista, con almeno una edizione in Italia; un nome per risposta."},
  {"question_code": "20.01.70", "question": "Cita un animale selvatico autoctono che è attivo soprattutto di notte.", "note": "Conta solo un animale selvatico che vive naturalmente in Italia, San Marino, Città del Vaticano, Malta o Ticino e che è attivo soprattutto di notte; animali domestici e specie solo introdotte non contano."},
  {"question_code": "20.02.130", "question": "Cita una razza di cane nata in Italia o a Malta.", "note": "Una razza di cane originaria dell'Italia o di Malta."}
]
```
