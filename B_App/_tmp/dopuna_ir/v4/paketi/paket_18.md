# Package 18 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "12.05.71", "question": "Wymień torebkę lub torbę, którą nosi się przede wszystkim w ręku.", "note": "Liczy się każda torebka, torba, walizka lub teczka noszona głównie w ręku; nie liczą się plecaki, saszetki i torby noszone na ramieniu lub plecach."},
  {"question_code": "12.06.160", "question": "Wymień nakrycie głowy, które ludzie w tym regionie noszą na co dzień lub w czasie wolnego.", "note": "Liczy się każde nakrycie głowy noszone na co dzień lub w czasie wolnym, także sportowe lub ochronne; nie liczą się spinki i ozdoby do włosów."},
  {"question_code": "13.01.160", "question": "Wymień serial lub film kryminalny albo policyjny z Polski, Czech, Słowacji lub Węgier.", "note": "Tylko tytuły z krajów V4, nie z Niemiec, Austrii ani Szwajcarii."},
  {"question_code": "13.01.161", "question": "Wymień autora kryminałów, który pochodzi z Polski, Czech, Słowacji lub Węgier albo tam mieszka.", "note": "Liczy się nazwisko lub pseudonim autora piszącego kryminały, thrillery lub powieści detektywistyczne, który pochodzi z jednego z tych czterech krajów albo tam mieszka; nie liczą się autorzy zagraniczni ani pisarze bez kryminałów."},
  {"question_code": "13.02.160", "question": "Wymień autorkę lub autora książek dla dzieci, urodzonego lub działającego w Polsce, Czechach, na Słowacji albo na Węgrzech.", "note": "Liczy się autor lub autorka, który pisał książki dla dzieci i jest związany z jednym z tych czterech krajów; autorzy zagraniczni (np. Astrid Lindgren) się nie liczą."}
]
```
