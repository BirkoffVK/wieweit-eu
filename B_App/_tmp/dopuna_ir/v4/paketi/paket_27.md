# Package 27 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "19.05.70", "question": "Wymień dyscyplinę sportu z piłką, w której gra się kijem lub rakietą.", "note": "Liczy się dyscyplina, w której piłkę odbija się rakietą lub uderza kijem; nie liczą się sporty z krążkiem (np. hokej na lodzie) ani z lotką (badminton)."},
  {"question_code": "19.06.160", "question": "Wymień tenisistkę lub tenisistę z Polski, Czech, Słowacji lub Węgier, który/która zagrał(a) w finale turnieju ATP lub WTA.", "note": "Podaj jedno nazwisko; w jednej odpowiedzi tylko jedna osoba."},
  {"question_code": "19.06.161", "question": "Wymień rajd samochodowy, który odbywa się w Polsce, Czechach lub na Słowacji.", "note": "Podaj nazwę rajdu; jeden rajd w jednej odpowiedzi."},
  {"question_code": "20.01.70", "question": "Wymień dzikie zwierzę występujące w naszym regionie, które jest aktywne głównie w nocy.", "note": "Liczy się dziki gatunek naturalnie żyjący w Polsce, Czechach, na Słowacji lub na Węgrzech, znany jako aktywny głównie nocą; nie liczą się zwierzęta domowe ani gatunki spoza regionu."},
  {"question_code": "20.02.160", "question": "Wymień rasę psa, która powstała w Polsce, na Węgrzech, w Czechach lub na Słowacji.", "note": "Rasa musi pochodzić z Polski, Węgier, Czech lub Słowacji; nazwa kraju nie musi występować w nazwie rasy."}
]
```
