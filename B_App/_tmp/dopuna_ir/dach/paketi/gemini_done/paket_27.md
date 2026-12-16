# Package 27 – long answer lists for a quiz game (German-speaking region)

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
  {"question_code": "18.02.70", "question": "Nenne einen Fußballverein aus DE, AT oder CH, der in der zweiten oder dritten Liga seines Landes spielt oder gespielt hat.", "note": "Zählt: 2. Bundesliga und 3. Liga (DE), 2. Liga (AT), Challenge League und Promotion League (CH). Nicht: Bundesliga, Super League, Regionalligen, Amateurligen, Reserveteams."},
  {"question_code": "18.03.70", "question": "Nenne ein Fußballstadion im DACH-Raum, das nach einer Firma oder Marke benannt ist.", "note": "Der Stadionname enthält den Namen einer Firma, Marke oder eines Sponsors. Orts-, Personen- und Vereinsnamen zählen nicht."},
  {"question_code": "18.04.70", "question": "Nenne einen Spieler, der bei einer WM-Endrunde für Deutschland, Österreich oder die Schweiz mindestens ein Spiel bestritten hat.", "note": "Nur Spieler auf dem Platz, nicht Trainer. Qualifikationsspiele zählen nicht, nur die Endrunde."},
  {"question_code": "19.01.70", "question": "Nenne eine olympische Sommersportart, bei der mit einem Ball gespielt wird.", "note": "Nur Sportarten im Sommerprogramm der Spiele (Paris 2024). Federball/Badminton zählt nicht."},
  {"question_code": "19.02.70", "question": "Nenne eine Wintersportart, die auf Eis stattfindet.", "note": "Nur Sportarten, die auf einer Eisfläche oder Eisbahn stattfinden; keine Sportarten, die auf Schnee oder mit Skiern ausgeübt werden."}
]
```
