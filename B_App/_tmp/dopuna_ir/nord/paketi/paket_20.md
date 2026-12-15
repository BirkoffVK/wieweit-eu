# Package 20 – long answer lists for a quiz game (Nordic and Baltic countries)

You are helping with a daily word quiz played in **Sweden, Norway, Denmark, Finland, Iceland, Estonia, Latvia and Lithuania**. Each question asks the player to **name one thing**
(e.g. "Nämn en grönsak"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Swedish**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (Sweden, Norway, Denmark, Finland, Iceland, Estonia, Latvia and Lithuania) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional or Finland-Swedish word for the same thing**, common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Swedish** (standard spelling with å, ä, ö); everyday wording; names short (as a player would type them).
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
    ["Aubergine"],
    ["Zucchini", "Squash"],
    ["Kålrot", "Rotabagge"]
  ]
}
```

## Questions

```json
[
  {"question_code": "14.03.71", "question": "Nämn en musikgenre som uppstod eller slog igenom på 1970-talet.", "note": "Genren ska ha sitt ursprung eller sitt genombrott på 1970-talet; enskilda artister, album och låtar räknas inte, och breda samlingsnamn som rock eller pop godtas inte."},
  {"question_code": "14.04.175", "question": "Nämn en musikfestival i Norden eller Baltikum som hålls utomhus.", "note": "Festivalen ska hållas helt eller huvudsakligen under bar himmel i ett av regionens länder; inomhusfestivaler, klubbveckor och enskilda konserter räknas inte, men nedlagda festivaler får räknas."},
  {"question_code": "14.04.176", "question": "Nämn en konsertlokal i Norden eller Baltikum, till exempel en arena, stadion, konserthus eller utomhusscen.", "note": "Lokalen ska ligga i ett av regionens länder och vara känd för konserter; städer, orter och företag räknas inte, men lokalens officiella eller tidigare namn accepteras."},
  {"question_code": "14.05.175", "question": "Nämn en klassisk tonsättare som är född i Norden eller Baltikum.", "note": "Tonsättaren ska vara född i ett av regionens länder och ha skrivit klassisk konstmusik (orkester, kammarmusik, opera, körmusik); dirigenter, solister, folkmusik, pop och filmmusik räknas inte."},
  {"question_code": "14.06.70", "question": "Nämn en internationell musiklegend som bara är känd under ett enda namn.", "note": "Endast musiker eller sångare som är internationellt kända under ett enda ord (artistnamn eller förnamn). Grupper, namn med två eller flera ord (t.ex. Lady Gaga, Iggy Pop) och artister som bara är kända i ett land räknas inte."}
]
```
