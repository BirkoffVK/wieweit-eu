# Package 01 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "01.02.160", "question": "Wymień duże miasto w krajach V4, przez którego obszar miejski przepływa rzeka.", "note": "Liczy się miasto liczące około 100 tysięcy mieszkańców lub więcej, w którego granicach administracyjnych faktycznie płynie rzeka; nie liczą się miasta leżące tylko w pobliżu rzeki."},
  {"question_code": "01.04.160", "question": "Wymień region winiarski lub winogrodniczy w krajach V4.", "note": "Liczy się region lub podregion winiarski (nie pojedyncza winnica ani marka wina) z jednego z czterech krajów; nazwa może być w języku danego kraju."},
  {"question_code": "01.05.70", "question": "Wymień wyspę, która jest popularnym celem wakacji.", "note": "Liczy się każda wyspa, na której wypoczywają ludzie z regionu, także zagraniczna (np. na Morzu Śródziemnym lub w Chorwacji). Nie liczą się półwyspy ani wyspy bez znaczenia turystycznego."},
  {"question_code": "02.01.160", "question": "Wymień miasto, które leży bezpośrednio nad Dunajem.", "note": "Liczy się miasto, przez które lub tuż przy którym płynie Dunaj: na Słowacji, na Węgrzech albo w sąsiedniej Austrii (Wiedeń jest poprawną odpowiedzią). Miasta leżące tylko przy dopływach Dunaju się nie liczą."},
  {"question_code": "02.02.160", "question": "Wymień miejscowość w regionie V4, która leży nad brzegiem jeziora.", "note": "Liczy się miejscowość bezpośrednio nad brzegiem jeziora naturalnego lub zbiornika, np. Balaton, jeziora mazurskie, Hévíz. Nie liczą się miasta tylko w pobliżu jeziora ani nad rzeką."}
]
```
