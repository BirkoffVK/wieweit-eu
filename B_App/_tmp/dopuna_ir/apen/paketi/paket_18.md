# Package 18 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "13.05.130", "question": "Cita un attore o un'attrice italiano/a che ha recitato in un film di Hollywood.", "note": "Un solo nome per risposta; solo attori e attrici italiani che hanno girato film prodotti negli Stati Uniti."},
  {"question_code": "13.05.131", "question": "Cita un regista italiano noto soprattutto per western, horror o thriller.", "note": "Un solo nome per risposta; regista italiano di film di genere (western, horror, thriller)."},
  {"question_code": "13.06.130", "question": "Cita una serie televisiva italiana o maltese di culto, di cui si parla ancora anni dopo.", "note": "Vale solo una serie televisiva (non un film, né un programma di varietà) prodotta o trasmessa in Italia, Malta, San Marino o nel Canton Ticino che abbia un forte status di culto."},
  {"question_code": "14.01.130", "question": "Cita un cantante o un gruppo musicale di questa regione.", "note": "Valgono cantanti e band nati o formatisi in Italia, San Marino, Malta, Ticino o Città del Vaticano; non valgono artisti stranieri, anche se molto noti in Italia."},
  {"question_code": "14.02.130", "question": "Cita uno strumento tradizionale della musica popolare di questa regione.", "note": "Valgono strumenti tradizionali o popolari di Italia, San Marino, Malta e Ticino; non valgono strumenti moderni o importati come chitarra elettrica, batteria o pianoforte."}
]
```
