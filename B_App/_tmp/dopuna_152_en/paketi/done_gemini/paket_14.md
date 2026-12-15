# Package 14 – long answer lists for a quiz game

You are helping with a daily word quiz played across Europe and the Americas (North, Central and South America). Each question asks the player to **name one thing**
(e.g. "Name a vegetable"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players in some country of Europe or the Americas might know and type.

Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions (e.g. "Name a planet", "Name an EU country") get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across Europe and the Americas:** include things known in any country of Europe, North, Central or South America
   (local dishes, regional animals, national brands, local sports…), not only British or international ones – as long as they fit the question.
   Things from other parts of the world also count if they are known in Europe or the Americas.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, US spelling, common abbreviation. No translations into other languages. Max. 5 aliases.

## Rules

- British English, everyday wording; places and people in their usual English form; names short (as a player would type them).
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
  "question_code": "08.01.01",
  "answers": [
    ["Carrot"],
    ["Aubergine", "Eggplant"],
    ["Kohlrabi"]
  ]
}
```

## Questions

```json
[
  {"question_code": "12.04.07", "question": "Name something used for sewing or dressmaking.", "note": "Tools, equipment and materials count."},
  {"question_code": "12.05.01", "question": "Name a fashion accessory that you wear.", "note": "Jewellery, hats, bags, belts and similar items count; clothes do not."},
  {"question_code": "12.05.10", "question": "Name a well-known luxury or watch brand.", "note": null},
  {"question_code": "12.06.04", "question": "Name a piece of workwear used in the trades or industry.", "note": "Clothes and protective equipment worn at work count."},
  {"question_code": "13.01.03", "question": "Name a famous fictional detective or inspector (book, film or TV).", "note": null}
]
```
