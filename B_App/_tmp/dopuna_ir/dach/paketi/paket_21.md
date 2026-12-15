# Package 21 – long answer lists for a quiz game (German-speaking region)

You are helping with a daily word quiz played in **Germany, Austria, Switzerland and Liechtenstein**. Each question asks the player to **name one thing**
(e.g. "Nenne ein Gemüse"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in Germany, Austria, Switzerland or Liechtenstein might know and type.

The questions are in **German**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any part of Germany, Austria, Switzerland or Liechtenstein
   (regional dishes, local brands, dialect words, regional customs, local sports…) – as long as they fit the question.
   Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **Austrian or Swiss word for the same thing** (e.g. Tomate / Paradeiser, Fahrrad / Velo), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in German** (standard spelling with ä, ö, ü, ß); everyday wording; names short (as a player would type them).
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
    ["Karotte", "Möhre", "Rüebli"],
    ["Aubergine", "Melanzani"],
    ["Kohlrabi"]
  ]
}
```

## Questions

```json
[
  {"question_code": "14.03.71", "question": "Nenne eine Musikrichtung, die in den 1970er-Jahren entstanden ist oder dort ihren Durchbruch hatte.", "note": "Genre, das in den 1970er-Jahren entstanden ist oder dort seinen Durchbruch hatte; Künstler und Bands zählen nicht."},
  {"question_code": "14.04.70", "question": "Nenne ein Musikfestival im DACH-Raum, das unter freiem Himmel stattfindet.", "note": "Das Festival muss in DE, AT, CH oder LI stattfinden und überwiegend im Freien laufen. Einzelne Konzerte oder Tourneen zählen nicht."},
  {"question_code": "14.04.71", "question": "Nenne einen Veranstaltungsort für Konzerte im DACH-Raum (Halle, Stadion, Konzerthaus oder Freilichtbühne).", "note": "Ein Gebäude, eine Halle, ein Stadion oder eine Freilichtbühne in DE, AT, CH oder LI, in der regelmäßig Konzerte stattfinden. Festivalgelände zählen nicht."},
  {"question_code": "14.05.70", "question": "Nenne einen klassischen Komponisten, der im DACH-Raum geboren wurde.", "note": "Geburtsort in Deutschland, Österreich, der Schweiz oder Liechtenstein; wo er gearbeitet oder gelebt hat, zählt nicht; Nachname reicht."},
  {"question_code": "14.06.70", "question": "Nenne eine internationale Musiklegende, die nur unter einem einzigen Namen bekannt ist.", "note": "Nur Solokünstler mit einem einzigen Künstlernamen (z. B. Madonna, Falco); keine Bands und keine Namen aus Vor- und Nachname (z. B. Udo Jürgens, Freddie Mercury)."}
]
```
