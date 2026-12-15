# Package 33 – long answer lists for a quiz game (British Isles)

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
  {"question_code": "22.02.71", "question": "Name a constellation that can be seen in the night sky from the British Isles.", "note": "Only constellations that can be seen from the British Isles or Ireland at some time of the year count, not southern ones such as the Southern Cross, and asterisms such as the Plough count only through their constellation."},
  {"question_code": "22.03.100", "question": "Name an old unit of length, weight or quantity that was once used in Britain or Ireland.", "note": "Must be a traditional non-metric unit that was used in Britain or Ireland in the past; it may still be used today. Metric units, money (the pound as currency) and units used only in other countries do not count."},
  {"question_code": "22.03.70", "question": "Name a unit of physics named after a person.", "note": "Only units of physics whose name honours a real person count, not prefixes such as kilo- and not units of other fields such as the mile."},
  {"question_code": "22.04.100", "question": "Name an invention by an inventor or company from Great Britain or Ireland.", "note": "The inventor must be born in or mainly working in Britain or Ireland, or the company must be founded there, and the invention must be credited to them. Discoveries and copies do not count."},
  {"question_code": "22.06.100", "question": "Name a mathematician who was born in, or spent a significant part of their career in, Great Britain or Ireland.", "note": "Born in, or a significant part of their career spent in, Great Britain, Northern Ireland or the Republic of Ireland."}
]
```
