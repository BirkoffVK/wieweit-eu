# Package 05 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "04.06.160", "question": "Wymień rzekę, która płynie przez co najmniej dwa z czterech krajów regionu: Polskę, Czechy, Słowację lub Węgry.", "note": "Tylko rzeki płynące przez co najmniej dwa z tych krajów; nie liczą się rzeki z jednego kraju."},
  {"question_code": "04.06.161", "question": "Wymień kanał wodny, który leży w Polsce, Czechach, na Słowacji lub na Węgrzech.", "note": "Tylko kanały na terenie tych czterech krajów; bez kanałów poza regionem."},
  {"question_code": "05.01.70", "question": "Wymień coś, co warto zabrać w bagażu, gdy pada deszcz.", "note": "Liczy się przedmiot chroniący przed deszczem, który można zabrać ze sobą; nie liczą się zwykłe ubrania bez właściwości przeciwdeszczowych ani sprzęt plażowy."},
  {"question_code": "05.02.160", "question": "Wymień kraj spoza Polski, Czech, Słowacji i Węgier, do którego ludzie z tych krajów chętnie jeżdżą na urlop.", "note": "Liczy się państwo spoza Polski, Czech, Słowacji i Węgier, a nie miasto ani region; kraje z tych czterech państw się nie liczą."},
  {"question_code": "05.03.70", "question": "Wymień jeden przedmiot z wyposażenia campingowego lub outdoorowego.", "note": "Liczy się pojedynczy przedmiot używany podczas campingu lub wycieczek outdoorowych; nie liczą się marki, miejsca ani czynności."}
]
```
