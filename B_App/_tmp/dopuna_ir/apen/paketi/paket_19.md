# Package 19 – long answer lists for a quiz game (Italy and Malta)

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
  {"question_code": "14.02.71", "question": "Cita uno strumento a corda che si suona pizzicando le corde.", "note": "Valgono strumenti a corde suonati pizzicando con dita o plettro, anche elettrici o tradizionali; non valgono strumenti ad arco o a percussione come violino, violoncello o pianoforte."},
  {"question_code": "14.03.70", "question": "Cita un genere musicale nato negli Stati Uniti.", "note": "Valgono generi la cui origine principale è negli USA; non valgono generi nati altrove, come reggae, samba, canzone napoletana o heavy metal."},
  {"question_code": "14.03.71", "question": "Cita un genere musicale nato negli anni Settanta o che in quel decennio ha avuto la sua affermazione.", "note": "Vale solo un genere musicale (non un artista o una band) nato negli anni Settanta o affermatosi allora; generi nati prima del 1970 o dopo non valgono, e nemmeno termini generici come \"rock\" o \"pop\"."},
  {"question_code": "14.04.130", "question": "Cita un festival musicale che si svolge in gran parte all'aperto in questa regione.", "note": "Vale un festival musicale che si svolge in gran parte all'aperto in Italia, San Marino, Città del Vaticano, Malta o Ticino; non valgono singoli concerti, festival solo in sale chiuse o manifestazioni di altro genere."},
  {"question_code": "14.04.131", "question": "Cita una sala, un teatro, uno stadio o un'arena all'aperto dove si tengono concerti in questa regione.", "note": "Vale un luogo fisso (sala, teatro, stadio o arena all'aperto) dove si tengono concerti in Italia, San Marino, Città del Vaticano, Malta o Ticino; non valgono città, festival o locali generici."}
]
```
