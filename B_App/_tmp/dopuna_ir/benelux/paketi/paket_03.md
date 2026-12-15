# Package 03 – long answer lists for a quiz game (Benelux)

You are helping with a daily word quiz played in **the Netherlands, Belgium and Luxembourg**. Each question asks the player to **name one thing**
(e.g. "Noem een groente"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Dutch**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (the Netherlands, Belgium and Luxembourg) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **Flemish (Belgian Dutch) word for the same thing** (e.g. paprika / kroot), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Dutch** (standard spelling); everyday wording; names short (as a player would type them).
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
    ["Courgette"],
    ["Rode biet", "Kroot"]
  ]
}
```

## Questions

```json
[
  {"question_code": "02.04.71", "question": "Noem een eiland in de Middellandse Zee waar je met een veerboot naartoe kunt.", "note": "Telt elk eiland in de Middellandse Zee (ook de Adriatische en de Egeïsche Zee) waar een reguliere veerdienst voor passagiers of auto's naartoe vaart. Eilanden die alleen per vliegtuig of over een vaste brug bereikbaar zijn, tellen niet."},
  {"question_code": "02.06.205", "question": "Noem een plaats in de Benelux die direct aan een landsgrens ligt.", "note": "Telt alleen plaatsen in Nederland, België of Luxemburg die direct aan de grens met een ander land liggen. Plaatsen die alleen dicht bij de grens liggen, en steden buiten de Benelux zoals Aken, tellen niet."},
  {"question_code": "03.02.205", "question": "Noem een plaats in Nederland of België waar een internationale hogesnelheidstrein, zoals een Thalys of Eurostar, planmatig stopt.", "note": "Alleen plaatsen in Nederland of België; per antwoord één plaats."},
  {"question_code": "03.04.205", "question": "Noem een luchthaven in de Benelux waar reguliere passagiers-lijnvluchten vertrekken.", "note": "Telt alleen luchthavens in Nederland, België of Luxemburg met geplande lijnvluchten voor passagiers. Charterluchthavens, vrachtluchthavens en militaire vliegvelden tellen niet, en ook luchthavens buiten de Benelux niet."},
  {"question_code": "03.05.205", "question": "Noem een bedrijf of merk dat bus-, tram-, metro- of treinvervoer uitvoert in Nederland, België of Luxemburg.", "note": "Alleen vervoerders of merken met een eigen naam; geen tickets, abonnementen of haltes."}
]
```
