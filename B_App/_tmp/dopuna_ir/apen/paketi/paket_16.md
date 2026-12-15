# Package 16 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "12.04.70", "question": "Cita un tessuto o un materiale con cui si fanno i vestiti.", "note": "Conta un tessuto o materiale da cui si confezionano abiti; non contano i capi finiti (come jeans o maglietta), i colori e i tipi di tessitura."},
  {"question_code": "12.05.70", "question": "Cita un gioiello che si porta al collo.", "note": "Conta un gioiello o ciondolo indossato attorno al collo (collana, catenina, ciondolo); non contano orecchini, anelli, braccialetti né sciarpe o cravatte."},
  {"question_code": "12.05.71", "question": "Cita una borsa che si tiene soprattutto in mano.", "note": "Conta ogni borsa o valigetta che si porta principalmente in mano, anche se può avere una tracolla; non contano zaini, borse da viaggio con ruote e borse da computer che si indossano sulle spalle."},
  {"question_code": "12.06.130", "question": "Cita un copricapo che le persone indossano nella vita quotidiana o nel tempo libero.", "note": "Conta ogni copricapo o oggetto che copre la testa, anche sportivo o da lavoro; non contano gli accessori per capelli come fasce, fermagli e forcine."},
  {"question_code": "13.01.130", "question": "Cita una città reale dell'Italia o del Vaticano in cui è ambientata una serie TV poliziesca o un romanzo giallo famoso.", "note": "Solo città reali, non luoghi fittizi come Vigàta; la città deve essere lo sfondo principale della serie o del romanzo."}
]
```
