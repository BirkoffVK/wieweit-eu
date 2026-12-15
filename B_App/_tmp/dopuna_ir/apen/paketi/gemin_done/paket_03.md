# Package 03 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "03.04.130", "question": "Cita un aeroporto della regione da cui partono voli di linea regolari.", "note": "Conta solo aeroporti della regione (Italia, Malta, Ticino) da cui partono regolarmente voli di linea, non voli charter o solo di aviazione generale; San Marino e Città del Vaticano non hanno un aeroporto proprio."},
  {"question_code": "03.05.130", "question": "Cita un'azienda di trasporto pubblico italiana o ticinese (bus, tram, metro o treno).", "note": "Il nome di un'azienda di trasporto pubblico in Italia o nel Canton Ticino; una sola azienda."},
  {"question_code": "03.05.71", "question": "Cita un biglietto o un abbonamento con cui si può viaggiare sui mezzi pubblici locali.", "note": "Conta ogni biglietto o abbonamento valido su bus, tram, metro o treni regionali nella regione; non contano le carte di sconto che non danno diritto a viaggiare né i biglietti per treni a lunga percorrenza."},
  {"question_code": "03.06.130", "question": "Cita una città della regione che ha un porto.", "note": "Conta ogni città o paese della regione con un porto marittimo, lacustre o fluviale in uso; non contano città senza accesso navigabile all'acqua né località che hanno solo una spiaggia o un approdo privato."},
  {"question_code": "03.06.131", "question": "Cita un ponte famoso della regione.", "note": "Conta ogni ponte noto della regione (in Italia, San Marino, Città del Vaticano, Malta o Ticino), anche pedonale o storico; non contano viadotti autostradali senza nome proprio né ponti non più esistenti."}
]
```
