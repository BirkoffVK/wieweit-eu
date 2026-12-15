# Package 35 – long answer lists for a quiz game (Benelux)

You are helping with a daily word quiz played in **the Netherlands, Belgium and Luxembourg**. Each question asks the player to **name one thing**
(e.g. "Noem een groente"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Dutch**. Below are 4 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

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
  {"question_code": "23.03.205", "question": "Noem een ministerie van Nederland, België of Luxemburg.", "note": "Alleen nationale ministeries; geen regionale, provinciale of gemeentelijke diensten en geen Europese instellingen."},
  {"question_code": "23.04.205", "question": "Noem een heerser (keizer, koning, koningin, groothertog, hertog of graaf) die op het grondgebied van het huidige Benelux heeft geregeerd.", "note": "Telt alleen echte regerende vorsten die op het grondgebied van Nederland, België of Luxemburg hebben geregeerd, ook als dat gebied toen deel was van een groter rijk; stadhouders en regenten tellen niet."},
  {"question_code": "23.04.206", "question": "Noem een historische vrouw die in de Benelux heeft geleefd of gewerkt.", "note": "Telt alleen overleden vrouwen die in Nederland, België of Luxemburg hebben geleefd of gewerkt; levende personen en fictieve figuren tellen niet."},
  {"question_code": "24.05.205", "question": "Noem een taal die verwant is met het Nederlands.", "note": "Telt alleen talen uit dezelfde Germaanse taalfamilie als het Nederlands, ook regionale talen en dialectgroepen die als aparte taal gelden; Romaanse talen zoals Frans, Spaans en Italiaans tellen niet."}
]
```
