# Package 20 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "14.01.160", "question": "Wymień wykonawcę lub zespół z Polski, Czech, Słowacji lub Węgier, który śpiewa głównie w języku swojego kraju, a nie po angielsku.", "note": "Liczą się wykonawcy z czterech krajów regionu, którzy śpiewają głównie w języku swojego kraju; nie liczą się zagraniczne gwiazdy spoza regionu (np. Rammstein) ani artyści śpiewający głównie po angielsku."},
  {"question_code": "14.02.160", "question": "Wymień tradycyjny instrument ludowy z Polski, Czech, Słowacji lub Węgier.", "note": "Liczy się instrument o długiej tradycji w muzyce ludowej co najmniej jednego z tych czterech krajów; nie liczą się instrumenty nowoczesne (np. gitara elektryczna, syntezator) ani instrumenty z innych regionów (np. bandura, balalajka)."},
  {"question_code": "14.02.71", "question": "Wymień instrument strunowy, na którym struny szarpie się palcami lub plektronem.", "note": "Liczą się instrumenty, na których gra się szarpaniem strun; nie liczą się instrumenty smyczkowe (np. skrzypce, wiolonczela) ani instrumenty z młoteczkami (np. fortepian)."},
  {"question_code": "14.03.70", "question": "Wymień gatunek muzyczny, którego korzenie są w Stanach Zjednoczonych.", "note": "Liczy się gatunek muzyczny, który powstał w USA; nie liczą się pojedynczy wykonawcy ani gatunki z innych krajów, np. metal (Wielka Brytania) czy reggae (Jamajka)."},
  {"question_code": "14.03.71", "question": "Wymień gatunek muzyki, który powstał w latach 70. XX wieku lub wtedy przełamał się do szerokiej publiczności.", "note": "Liczy się tylko nazwa gatunku, nie zespół, wykonawca ani utwór; gatunki i podgatunki powstałe po 1979 roku się nie liczą."}
]
```
