# Package 07 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "06.03.70", "question": "Cita una materia prima naturale tratta dalla terra o dalla roccia usata in edilizia.", "note": "Vale una materia prima naturale estratta dal suolo o dalla roccia e usata in costruzione, non un prodotto lavorato come cemento o mattoni; contano materiali di tutti i Paesi della regione."},
  {"question_code": "06.03.71", "question": "Cita un prodotto in legno usato in edilizia.", "note": "Vale un prodotto ricavato dal legno (trave, pannello, tavola, infisso, rivestimento), non una specie di albero o un semplice pezzo di legno grezzo; contano prodotti di tutti i Paesi della regione."},
  {"question_code": "06.04.70", "question": "Cita un oggetto fissato al muro con tasselli.", "note": "Conta qualsiasi oggetto appeso o montato a parete con tasselli, anche mensole, arredi e apparecchi; non contano i tasselli, le viti o i chiodi da soli."},
  {"question_code": "06.05.70", "question": "Cita una macchina o un attrezzo usato in un cantiere edile.", "note": "Conta solo macchine, veicoli o attrezzi utilizzati direttamente in un cantiere; non contano materiali da costruzione come cemento, mattoni o ferro."},
  {"question_code": "06.06.70", "question": "Cita un pavimento che si può posare in una casa.", "note": "Conta solo i tipi o i materiali di pavimentazione posabili in abitazioni; non contano i sottofondi come il massetto o i rivestimenti per pareti."}
]
```
