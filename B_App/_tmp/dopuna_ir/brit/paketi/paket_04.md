# Package 04 – long answer lists for a quiz game (British Isles)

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
  {"question_code": "03.05.71", "question": "Name a ticket, pass or card that lets you travel on public transport.", "note": "Name any ticket, pass or card that allows travel on buses, trains, trams or the Underground; a railcard that only gives discounts does not count, and general words like \"ticket\" alone are not enough."},
  {"question_code": "03.06.100", "question": "Name a town or city in the region that has a port.", "note": "Name any town or city in Great Britain, Northern Ireland or the Republic of Ireland that has a sea, river or ferry port; a place that only has a marina for leisure boats, or a port only in another country, does not count."},
  {"question_code": "03.06.101", "question": "Name a famous bridge in Great Britain, Northern Ireland or the Republic of Ireland.", "note": "Name any bridge physically located in the region, road, rail or footbridge alike; bridges abroad such as the Golden Gate or Rhine bridges do not count, and a general answer like \"a bridge\" is not accepted."},
  {"question_code": "04.01.70", "question": "Name a lake in Great Britain or Ireland where you can go swimming in summer.", "note": "Name any lake in Great Britain, Northern Ireland or the Republic of Ireland where swimming in summer is possible and normal; a sea, river, reservoir without swimming access, or lake only in another country does not count."},
  {"question_code": "04.01.71", "question": "Name a lake surrounded by high mountains.", "note": "Name a lake in Britain or Ireland that lies in a valley or basin with high mountains or fells around it; lochs or lakes flanked only by low hills, and reservoirs, do not count."}
]
```
