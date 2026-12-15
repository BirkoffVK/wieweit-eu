# Package 25 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "17.06.70", "question": "Cita un alimento o un piatto che in autunno è tipicamente servito in tavola in Italia, San Marino, Malta o Ticino.", "note": "Contano cibi e piatti tipici dell'autunno nella regione; non contano bevande, ingredienti da soli senza che siano un alimento, né luoghi o persone."},
  {"question_code": "18.02.130", "question": "Cita un club di calcio di Italia, San Marino o Ticino che gioca o ha giocato in seconda o terza serie del proprio paese (per San Marino vale la serie italiana in cui il club ha giocato).", "note": "Contano solo club noti o realmente militati in seconda o terza serie; non contano club che hanno giocato solo in prima serie o nelle serie inferiori alla terza."},
  {"question_code": "18.04.130", "question": "Cita un calciatore che ha giocato almeno una partita con l'Italia o la Svizzera in una fase finale dei Mondiali.", "note": "Conta solo chi ha disputato almeno una partita ufficiale in una fase finale dei Mondiali con la maglia dell'Italia o della Svizzera; non contano i convocati senza presenze, gli allenatori e i giocatori di San Marino, Malta o Città del Vaticano, perché quelle nazionali non sono mai arrivate ai Mondiali."},
  {"question_code": "19.01.70", "question": "Cita uno sport olimpico estivo in cui si gioca con una palla.", "note": "Conta ogni sport che fa parte del programma olimpico estivo e in cui si usa una palla (anche di tipo diverso); non contano gli sport invernali, quelli senza palla come il tiro con l'arco o il badminton (che usa il volano), né le varianti non olimpiche."},
  {"question_code": "19.03.70", "question": "Cita un attrezzo per allenarsi in palestra o a casa.", "note": "Conta solo un attrezzo o una macchina concreta per l'allenamento; esercizi, sport, marchi di abbigliamento e attrezzi senza nome proprio non contano."}
]
```
