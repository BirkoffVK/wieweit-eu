# Package 28 – long answer lists for a quiz game (Benelux)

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
  {"question_code": "19.03.70", "question": "Noem een trainingstoestel waarmee je in de sportschool of thuis traint.", "note": "Alleen apparaten of hulpmiddelen om mee te trainen tellen; geen oefeningen (zoals squats of push-ups) en geen sporten."},
  {"question_code": "19.05.70", "question": "Noem een balsport waarbij je de bal met een racket, batje, stick, club of slagstok speelt.", "note": "Alleen balsporten met een racket, batje, stick, club of slagstok; geen sporten met de handen of voeten (zoals voetbal of handbal) en geen sporten met een shuttle (zoals badminton)."},
  {"question_code": "19.06.205", "question": "Noem een wielerwedstrijd die in Nederland, België of Luxemburg wordt verreden.", "note": "Alleen officiële wegwedstrijden of baanwedstrijden die in Nederland, België of Luxemburg plaatsvinden."},
  {"question_code": "19.06.206", "question": "Noem een Formule-1-coureur uit Nederland, België of Luxemburg.", "note": "Alleen coureurs die minstens één Grand Prix van de Formule 1 hebben gereden."},
  {"question_code": "20.01.70", "question": "Noem een inheemse wilde diersoort die vooral 's nachts actief is.", "note": "Alleen in het wild levende dieren die van nature in Nederland, België of Luxemburg voorkomen; geen huisdieren en geen exoten (zoals de wasbeer)."}
]
```
