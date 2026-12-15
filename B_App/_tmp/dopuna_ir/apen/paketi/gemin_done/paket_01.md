# Package 01 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "01.02.130", "question": "Cita una grande città attraversata da un fiume.", "note": "Conta solo una città con almeno circa 80.000 abitanti nel suo territorio comunale, in Italia o nel Canton Ticino, con un fiume che la attraversa. Non contano i piccoli centri, le frazioni e le città che si trovano solo vicino a un fiume senza esserne attraversate."},
  {"question_code": "01.04.130", "question": "Cita una regione o una zona vinicola di questa area.", "note": "Conta solo una regione amministrativa o una zona vinicola con nome proprio e denominazione riconosciuta (es. Toscana, Langhe, Franciacorta), in Italia o nel Canton Ticino. Non contano singoli vitigni, marchi di cantine o singoli comuni che non danno il nome a una zona vinicola."},
  {"question_code": "01.05.70", "question": "Cita un'isola che è una meta di vacanza popolare.", "note": "Vale ogni isola dell'Italia o di Malta, purché sia una meta turistica nota; non valgono penisole, città costiere sulla terraferma, laghi o isole puramente industriali senza turismo."},
  {"question_code": "01.05.71", "question": "Cita una località termale con bagni termali, salsoiodici o di acque curative.", "note": "Valgono solo località dell'Italia con stabilimenti termali o bagni di acque curative riconosciuti; non valgono semplici fonti da bere, alberghi chiamati \"terme\" senza acqua termale né località di mare senza terme."},
  {"question_code": "01.06.130", "question": "Cita una città della regione con più di 100.000 abitanti.", "note": "Solo comuni con più di 100.000 abitanti secondo i dati ISTAT; una sola città per risposta."}
]
```
