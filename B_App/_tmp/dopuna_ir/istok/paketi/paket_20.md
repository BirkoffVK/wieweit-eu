# Package 20 – long answer lists for a quiz game (East and Caucasus)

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
  {"question_code": "14.03.71", "question": "Назви музичний напрямок, який виник у 1970-х роках або там здобув свій прорив.", "note": "Зараховуються лише музичні жанри й стилі, які виникли або стали популярними в 1970-х; назви окремих гуртів, виконавців, пісень і нових напрямків 1980-х і пізніше не зараховуються."},
  {"question_code": "14.04.220", "question": "Назви місце для концертів: зал, стадіон, концертний палац або відкриту сцену.", "note": "Зараховуються лише конкретні концертні майданчики (зали, стадіони, палаци культури й спорту, відкриті сцени) у країнах регіону; назви міст, загальні слова на кшталт «зал» або «стадіон» і музичні фестивалі не зараховуються."},
  {"question_code": "14.05.220", "question": "Назви композитора класичної (академічної) музики з цього регіону.", "note": "Зараховуються лише композитори серйозної (класичної) музики, які народилися або працювали в Україні, Грузії, Вірменії чи Азербайджані; автори естради, попу й народної музики не зараховуються."},
  {"question_code": "14.06.70", "question": "Назви міжнародну музичну легенду, яка відома лише під одним іменем.", "note": "Рахуються виконавці, відомі під одним іменем або псевдонімом, які є міжнародними зірками. Назви гуртів і імена з двох або більше слів не рахуються."},
  {"question_code": "15.01.70", "question": "Назви шкільний предмет, який викладають у загальноосвітній школі.", "note": "Рахуються назви предметів, які викладають у загальноосвітніх школах регіону. Гуртки, факультативи, вищі навчальні заклади та назви класів не рахуються."}
]
```
