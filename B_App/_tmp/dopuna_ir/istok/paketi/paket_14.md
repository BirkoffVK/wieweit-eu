# Package 14 – long answer lists for a quiz game (East and Caucasus)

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
  {"question_code": "09.06.221", "question": "Назви шоколадний батончик або шоколадну плитку, яку купують у кількох країнах регіону.", "note": "Враховуються шоколадні батончики та плитки, зокрема з начинкою; не враховуються цукерки, шоколадні набори, какао та інші шоколадні вироби, які не є батончиком або плиткою."},
  {"question_code": "10.01.70", "question": "Назви елемент керування в салоні автомобіля, яким водій або пасажир щось вмикає чи налаштовує.", "note": "Враховуються елементи в салоні, якими щось вмикають, вимикають або регулюють (кермо, педалі, важелі, кнопки, перемикачі, регулятори); не враховуються двигун, кузов, колеса та деталі, які водій не керує."},
  {"question_code": "10.02.70", "question": "Назви модель автомобіля, назва якої є назвою тварини.", "note": "Враховується лише назва моделі, яка є назвою тварини (або породи чи виду тварини); не враховуються назви марок і моделі, назви яких не є тваринами."},
  {"question_code": "10.03.70", "question": "Назви виробника шин.", "note": "Зараховуються назви компаній і марок шин (легкових, вантажних, мотоциклетних, сільськогосподарських). Назви моделей шин, розмірів і назви автомобілів не зараховуються."},
  {"question_code": "10.04.70", "question": "Назви те, що варто мати з собою в машині на випадок поломки або проколу.", "note": "Зараховуються предмети, речі та інструменти, які реально використовують при поломці, проколі, аварійній зупинці або допомозі на дорозі. Загальні слова на кшталт «інструменти» чи «аптечка» без уточнення не зараховуються, якщо вони не означають конкретний предмет; сама машина, паливо і страхівка не зараховуються."}
]
```
