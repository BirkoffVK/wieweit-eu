# Package 17 – long answer lists for a quiz game (British Isles)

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
  {"question_code": "11.06.70", "question": "Name a plant that is used to make creams, soaps, shampoos or bath products.", "note": "Any plant, or a part, oil or extract of a plant, used as an ingredient in such products counts; animal or mineral ingredients, such as beeswax, lanolin or clay, do not count."},
  {"question_code": "12.01.70", "question": "Name a fabric or material used to make warm winter clothing.", "note": "Name one fabric or material (e.g. wool, fleece); specific garments such as coats or jumpers and brand names do not count."},
  {"question_code": "12.03.100", "question": "Name a style of shoe or boot worn in Britain and Ireland.", "note": "Name one style of shoe or boot (e.g. wellies, brogues); materials, colours and general words such as \"shoes\" or \"footwear\" do not count, and brand names count only if they are used as a name for a style."},
  {"question_code": "12.04.70", "question": "Name a fabric or material used to make clothing.", "note": "Name one fabric or material (e.g. cotton, leather); specific garments and brand names do not count, and a fabric name that is only a pattern or weave name (e.g. \"plaid\") does not count."},
  {"question_code": "12.05.70", "question": "Name a piece of jewellery worn around the neck.", "note": "Name one type of neck jewellery (e.g. necklace, pendant, locket); earrings, rings, brooches and bracelets do not count, and a stone or metal name alone (e.g. \"gold\") does not count."}
]
```
