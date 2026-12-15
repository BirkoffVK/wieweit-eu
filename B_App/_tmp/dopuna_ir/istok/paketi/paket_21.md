# Package 21 – long answer lists for a quiz game (East and Caucasus)

You are helping with a daily word quiz played in **Ukraine, Georgia, Armenia and Azerbaijan**. Each question asks the player to **name one thing**
(e.g. "Назви овоч"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Ukrainian**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (Ukraine, Georgia, Armenia and Azerbaijan) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional Ukrainian word for the same thing**, common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Ukrainian** (Cyrillic script, Ukrainian spelling – no Russian words or Russian spellings); everyday wording; names short (as a player would type them).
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
    ["Баклажан", "Синенький"],
    ["Кабачок"],
    ["Картопля", "Бульба"]
  ]
}
```

## Questions

```json
[
  {"question_code": "15.01.71", "question": "Назви предмет, який використовують на уроці або беруть із собою на урок.", "note": "Рахуються предмети, які учні використовують на уроці або приносять із собою до школи. Меблі, приміщення та предмети, які не переносять на урок, не рахуються."},
  {"question_code": "15.02.70", "question": "Назви дрібний предмет, який зазвичай лежить у пеналі.", "note": "Рахуються дрібні канцелярські предмети, які учні зазвичай носять у пеналі. Великі предмети, як-от зошити, підручники чи рюкзаки, не рахуються."},
  {"question_code": "15.03.70", "question": "Назви карткову гру, у якій гравці беруть взятки.", "note": "Підходять лише ігри з взятками (кожна карта грає за взятку); ігри без взяток, як-от покер, ремі, очко чи УНО, не зараховуються."},
  {"question_code": "15.04.220", "question": "Назви іграшку для двору, яка працює без електрики, батарейок чи мотора.", "note": "Має бути іграшка для відкритого простору, що не потребує електрики, батарейок чи двигуна; ігрові майданчики (гойдалки, гірки) та спортивні снаряди не зараховуються."},
  {"question_code": "15.05.70", "question": "Назви начинку або намазку, яку кладуть на бутерброд, який беруть із собою до школи.", "note": "Має бути продукт, який кладуть на хліб або булку як бутерброд (намазка, м'ясо, сир тощо); самі хліб, булки та напої не зараховуються."}
]
```
