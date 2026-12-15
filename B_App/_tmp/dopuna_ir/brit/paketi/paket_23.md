# Package 23 – long answer lists for a quiz game (British Isles)

You are helping with a daily word quiz played in **the United Kingdom (England, Scotland, Wales, Northern Ireland) and Ireland**. Each question asks the player to **name one thing**
(e.g. "Name a vegetable"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **English**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (the United Kingdom (England, Scotland, Wales, Northern Ireland) and Ireland) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **Scottish, Irish or Welsh English word or spelling variant for the same thing** (e.g. swede / turnip / neep), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in English** (British spelling); everyday wording; names short (as a player would type them).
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
    ["Aubergine", "Eggplant"],
    ["Courgette", "Zucchini"],
    ["Swede", "Neep"]
  ]
}
```

## Questions

```json
[
  {"question_code": "15.05.70", "question": "Name a filling or spread that is often put in a packed-lunch sandwich in Britain and Ireland.", "note": "Only single fillings or spreads count, not whole sandwich types such as BLT or the word \"sandwich\" itself, and bread and butter do not count."},
  {"question_code": "15.05.71", "question": "Name a game people play in the school playground during break.", "note": "Any game children play together in the school playground or yard during break or lunchtime; games in PE lessons, solo games and video games do not count."},
  {"question_code": "15.06.71", "question": "Name a children's song that was sung in nursery or primary school in the 1970s to 2000s in at least two countries of this region.", "note": "The song must have been sung in nursery or primary school in the 1970s to 2000s in at least two of England, Scotland, Wales, Northern Ireland and the Republic of Ireland; songs only sung at home or in church do not count."},
  {"question_code": "16.02.70", "question": "Name an app or platform where you post photos or videos.", "note": "The app or platform must have as a main purpose posting or sharing photos or videos publicly or with followers; pure messaging apps and pure cloud storage do not count."},
  {"question_code": "16.02.71", "question": "Name a service you can use to make video calls.", "note": "One service or app per answer; brand and product names count, but general terms such as \"video call\" or \"webcam\" do not."}
]
```
