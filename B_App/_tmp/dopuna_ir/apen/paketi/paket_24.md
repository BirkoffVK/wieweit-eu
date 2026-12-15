# Package 24 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "17.01.71", "question": "Cita una figura o un simbolo del periodo di Avvento o di San Nicola/Natale presente in questa regione.", "note": "Conta una figura, un simbolo o una tradizione legata al periodo natalizio (dall'Avvento all'Epifania) usata in Italia, San Marino, Città del Vaticano, Malta o Ticino; non contano festività, cibi generici, città o singole chiese."},
  {"question_code": "17.02.130", "question": "Cita una città o un paese della regione famoso per il suo carnevale.", "note": "Conta solo un luogo della regione (Italia, San Marino, Malta, Ticino) che è noto per un proprio carnevale; regioni intere, altre città o semplici maschere senza luogo non contano."},
  {"question_code": "17.04.130", "question": "Cita una festività civile o religiosa che è giorno festivo in almeno due paesi della regione.", "note": "Conta solo una festa che è giorno festivo ufficiale in almeno due dei paesi o territori della regione (Italia, San Marino, Città del Vaticano, Malta, Ticino); feste valide in un solo paese non contano."},
  {"question_code": "17.05.70", "question": "Cita un'usanza, un cibo, una bevanda o un rito tipico della notte di Capodanno in questa regione.", "note": "Conta solo ciò che si fa, si mangia o si beve specificamente nella notte di San Silvestro/Capodanno in Italia, San Marino, Malta o Ticino; luoghi, persone e nomi generici della festa non contano."},
  {"question_code": "17.05.71", "question": "Cita un'usanza o un rito che può svolgersi a un matrimonio in Italia, San Marino, Malta o Ticino.", "note": "Contano solo usanze e riti legati alla cerimonia o alla festa (es. gesti, giochi, cortei); non contano piatti, luoghi e persone."}
]
```
