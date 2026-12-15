# Package 31 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "22.02.70", "question": "Cita un veicolo spaziale, una sonda o una stazione spaziale che è stato davvero lanciato nello spazio.", "note": "Contano solo veicoli spaziali, sonde o stazioni realmente lanciati; non contano i razzi lanciatori da soli, i progetti mai realizzati né le navicelle di fantasia come quelle di Star Trek o Star Wars."},
  {"question_code": "22.02.71", "question": "Cita una costellazione che si può vedere di notte nel cielo dall'Italia o dalla Svizzera italiana.", "note": "Contano solo costellazioni ufficiali visibili di notte dall'Italia o dalla Svizzera italiana, anche solo in parte o in certe stagioni; non contano stelle singole come Sirio, pianeti, galassie o asterismi che non sono costellazioni, come il Grande Carro usato solo come nome alternativo."},
  {"question_code": "22.03.130", "question": "Cita un'antica unità di misura di lunghezza, peso o quantità che si usava un tempo in questa regione.", "note": "Conta solo le unità tradizionali non più ufficiali, usate in Italia, Malta, San Marino o Ticino; non contano il metro, il chilogrammo, il litro e le altre unità moderne."},
  {"question_code": "22.03.70", "question": "Cita un'unità di misura della fisica che porta il nome di una persona.", "note": "Contano solo unità di misura della fisica (del Sistema Internazionale o di altri sistemi) il cui nome deriva da una persona reale; non contano prefissi, simboli isolati senza nome, unità di informatica, valute o unità senza un nome di persona."},
  {"question_code": "22.04.130", "question": "Cita un inventore o uno scienziato di questa regione: Italia, Malta, San Marino o Ticino.", "note": "Conta chi è nato o ha lavorato in Italia, Malta, San Marino o Ticino; non conta chi è nato altrove senza legami con questi luoghi."}
]
```
