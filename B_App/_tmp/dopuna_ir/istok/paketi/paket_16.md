# Package 16 – long answer lists for a quiz game (East and Caucasus)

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
  {"question_code": "11.03.71", "question": "Назви частину тіла або орган, для якого існує окремий лікар-спеціаліст.", "note": "Зараховується назва частини тіла або органа, для якого існує окремий лікар-спеціаліст; назви самих спеціалістів (наприклад, «окуліст» замість «очі») і загальні слова на кшталт «тіло» чи «організм» не приймаються."},
  {"question_code": "11.04.220", "question": "Назви лікарську рослину, яка дико росте в горах – у Карпатах чи на Кавказі.", "note": "Зараховуються лікарські рослини, що природно ростуть у горах регіону (Карпати, Кавказ, гірські райони Вірменії, Грузії та Азербайджану); рослини, які виключно вирощують у садах, не зараховуються."},
  {"question_code": "11.04.70", "question": "Назви лікарську рослину, яку можна вирощувати в саду або на городі.", "note": "Зараховуються лікарські та лікарсько-чайні рослини, які реально вирощують у садах або на городах регіону; дикі рослини без садової культури та звичайні овочі й прянощі без лікувального використання не зараховуються."},
  {"question_code": "11.05.70", "question": "Назви частину тіла, яка під час спорту найчастіше травмується.", "note": "Зараховуються частини тіла (суглоби, кістки, м'язи, сухожилля, зв'язки), які спортсмени найчастіше травмують у регіоні, наприклад у футболі, боксі, боротьбі чи бігу; загальні слова на кшталт \"тіло\" або \"організм\" не зараховуються."},
  {"question_code": "11.06.70", "question": "Назви рослину, з якої добувають речовини для кремів, мил, шампунів або засобів для ванни.", "note": "Зараховуються рослини, з яких добувають олії, екстракти, воду чи інші речовини, що реально використовують у косметичних засобах (крем, мило, шампунь, засіб для ванни); продукти, які мають лише харчове застосування, не зараховуються."}
]
```
