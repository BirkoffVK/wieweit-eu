# Package 28 – long answer lists for a quiz game (Central Europe)

You are helping with a daily word quiz played in **Poland, Czechia, Slovakia and Hungary**. Each question asks the player to **name one thing**
(e.g. "Wymień warzywo"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Polish**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (Poland, Czechia, Slovakia and Hungary) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional Polish word for the same thing** (e.g. ziemniak / kartofel / pyra), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Polish** (standard spelling with ą, ę, ł, ó, ś, ź, ż, ć, ń); everyday wording; names short (as a player would type them).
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
    ["Bakłażan", "Oberżyna"],
    ["Cukinia"],
    ["Ziemniak", "Kartofel", "Pyra"]
  ]
}
```

## Questions

```json
[
  {"question_code": "20.02.70", "question": "Wymień rasę psa, która dawniej pracowała jako pies pasterski do pędzenia lub pilnowania stad.", "note": "Liczy się rasa, która historycznie służyła do pędzenia lub pilnowania stad bydła lub owiec; nie liczą się rasy wyłącznie myśliwskie, stróżujące bez pracy przy stadzie ani mieszańce."},
  {"question_code": "20.03.160", "question": "Wymień ptaka drapieżnego, który gniazduje lub regularnie występuje w Polsce, Czechach, na Słowacji lub Węgrzech.", "note": "Liczy się dzienny ptak drapieżny (sokoły, orły, jastrzębie, myszołowy, kanie itp.), który gniazduje lub regularnie występuje w co najmniej jednym z tych czterech krajów; sowy się nie liczą."},
  {"question_code": "20.03.70", "question": "Wymień ptaka, który zimą zostaje u nas, nawet w najmroźniejsze zimy.", "note": "Liczy się ptak, który przez całą zimę przebywa w Polsce, Czechach, na Słowacji lub Węgrzech; gatunki wędrowne, które na zimę odlatują, się nie liczą."},
  {"question_code": "20.04.160", "question": "Wymień egzotyczne zwierzę, które ludzie w Polsce, Czechach, na Słowacji lub na Węgrzech trzymają w domu jako zwierzę domowe.", "note": "Podaj tylko zwierzęta spoza Europy lub mało typowe zwierzęta domowe; nie podawaj psów, kotów, królików ani chomików."},
  {"question_code": "20.04.70", "question": "Wymień zwierzę żyjące w ogrodzie zoologicznym, które pierwotnie nie pochodzi z Europy.", "note": "Liczy się zwierzę, którego naturalny areał leży poza Europą (Afryka, Azja, Ameryka, Australia itp.) i które można zobaczyć w zoo w tym regionie; zwierzęta rodzime Europy, np. niedźwiedź, wilk czy jeleń, się nie liczą."}
]
```
