# Package 30 – long answer lists for a quiz game (German-speaking region)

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
  {"question_code": "20.04.70", "question": "Nenne ein Tier, das im Zoo lebt und ursprünglich nicht aus Europa stammt.", "note": "Nur Wildtiere, deren natürliche Heimat außerhalb Europas liegt. Haustiere und in Europa heimische Tiere zählen nicht."},
  {"question_code": "20.04.71", "question": "Nenne einen Zoo, Tierpark oder Safaripark im DACH-Raum.", "note": "Name der Einrichtung, nicht nur der Ortsname. Gilt für DE, AT, CH und LI; Liechtenstein hat keinen eigenen größeren Zoo."},
  {"question_code": "20.05.70", "question": "Nenne ein Insekt, das im Sommer ums Licht oder ums Essen schwirrt.", "note": "Nur erwachsene Insekten, die man im Sommer ums Licht oder ums Essen fliegen sieht. Keine Spinnen, keine Vögel, keine Insekten, die man nur als Larve im Wasser oder Boden sieht."},
  {"question_code": "20.05.71", "question": "Nenne eine Spinne, der man in Häusern oder Gärten begegnet.", "note": "Nur echte Spinnen. Keine Weberknechte, keine Insekten. Die Spinne muss in DE, AT, CH oder LI vorkommen."},
  {"question_code": "20.06.70", "question": "Nenne ein Tier, das man auf einem Bauernhof antrifft.", "note": "Gilt für Nutztiere und Haustiere, die auf einem Bauernhof gehalten werden. Wildtiere und Zootiere zählen nicht."}
]
```
