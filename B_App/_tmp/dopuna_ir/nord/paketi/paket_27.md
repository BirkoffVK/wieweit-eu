# Package 27 – long answer lists for a quiz game (Nordic and Baltic countries)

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
  {"question_code": "19.02.70", "question": "Nämn en vintersport som utövas på is.", "note": "Sporten ska utövas på is, antingen på en isbana eller på frusen sjö eller sjö­is. Sporter på snö, backar eller vatten räknas inte."},
  {"question_code": "19.03.70", "question": "Nämn ett träningsredskap som man använder på gymmet eller hemma.", "note": "Redskap, maskin eller tillbehör för styrke-, kondition- eller rörlighetsträning; träningsställen, sporter, kläder och skor räknas inte."},
  {"question_code": "19.05.70", "question": "Nämn en sport där man spelar boll eller puck med klubba, stick eller racket.", "note": "Lag- eller racketsport där bollen eller pucken slås eller spelas med klubba, stick eller racket; sporter där man spelar med händer eller fötter räknas inte."},
  {"question_code": "19.06.175", "question": "Nämn en tennisspelare från Norden eller Baltikum som har vunnit minst en ATP- eller WTA-singeltitel.", "note": "Spelaren ska vara från ett land i regionen och ha minst en singeltitel."},
  {"question_code": "19.06.176", "question": "Nämn en rallyförare från Norden eller Baltikum som har vunnit minst ett VM-rally.", "note": "Föraren ska vara från ett land i regionen och ha vunnit minst ett VM-rally."}
]
```
