# Package 09 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "07.04.70", "question": "Cita un ufficio pubblico presso cui sbrigare pratiche burocratiche.", "note": "Vale solo un ente o ufficio pubblico concreto di Italia, San Marino, Città del Vaticano, Malta o Canton Ticino; non valgono attività generiche come \"burocrazia\" o \"documenti\" né uffici privati e banche."},
  {"question_code": "07.05.70", "question": "Cita un mestiere la cui attività principale consiste nel gestire denaro, conti o numeri.", "note": "Vale solo il nome concreto di una professione (non un settore come \"finanza\" o un'azienda); il lavoro principale deve essere gestire denaro, conti o numeri, anche in forma femminile."},
  {"question_code": "07.05.71", "question": "Cita un oggetto che si trova in quasi tutti gli uffici.", "note": "Vale solo un oggetto concreto che si trova nella maggior parte degli uffici (mobili, strumenti o apparecchi); non valgono luoghi o attività come \"ufficio\" o \"lavoro\"."},
  {"question_code": "07.06.70", "question": "Cita una professione del settore informatico.", "note": "Vale solo il nome concreto di una professione o di un ruolo informatico (es. sviluppatore, sistemista); non valgono settori, prodotti o aziende."},
  {"question_code": "07.06.71", "question": "Cita una professione in cui si scrivono soprattutto testi.", "note": "Conta solo un mestiere in cui la scrittura di testi è l'attività principale (anche copioni, libretti o articoli); non contano professioni in cui si scrive solo occasionalmente."}
]
```
