# Package 06 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "05.04.131", "question": "Cita una cattedrale o una basilica famosa.", "note": "Una cattedrale o basilica in Italia, Malta, San Marino, Città del Vaticano o nel Canton Ticino."},
  {"question_code": "05.04.132", "question": "Cita un castello, una rocca, una fortezza o un palazzo reale fortificato di questa regione.", "note": "Valgono castelli, rocche, fortezze, forti storici e reggie fortificate situati in Italia, San Marino, Malta o nel Canton Ticino; non valgono edifici senza caratteristiche di castello o fortezza né castelli di altri paesi."},
  {"question_code": "06.01.70", "question": "Cita uno strumento con cui si misurano lunghezze, distanze o angoli.", "note": "Valgono solo strumenti di misura per lunghezze, distanze o angoli, anche elettronici; non valgono unità di misura come centimetro o grado né strumenti per misurare peso o temperatura."},
  {"question_code": "06.02.70", "question": "Cita una marca di elettroutensili.", "note": "Valgono solo nomi di marche di utensili elettrici o a batteria (con motore o batteria), non tipi di prodotto come \"trapano\" o \"sega\"; contano marche di tutti i Paesi della regione."},
  {"question_code": "06.02.71", "question": "Cita una macchina a corrente o a batteria che si usa in giardino.", "note": "Valgono solo macchine per il lavoro in giardino con motore elettrico o a batteria, non attrezzi manuali; le macchine a benzina non contano."}
]
```
