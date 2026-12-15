# Package 23 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "15.05.70", "question": "Wymień dodatek, który najczęściej kładzie się na kanapkę do szkoły.", "note": "Liczy się dodatek na kanapce: wędlina, ser, warzywo, dżem, pasta lub słodkie smarowidło itp. Nie liczy się samo pieczywo ani rodzaj chleba."},
  {"question_code": "15.05.71", "question": "Wymień grę, w którą gra się w przerwie na szkolnym boisku.", "note": "Liczy się nazwa jednej gry lub zabawy, w którą dzieci grają podczas przerwy na boisku lub w szkole; nie liczą się ogólne określenia typu „sport” albo „zabawa”."},
  {"question_code": "16.02.70", "question": "Wymień aplikację lub platformę, na której publikuje się zdjęcia lub filmy.", "note": "Liczy się nazwa aplikacji lub serwisu, w którym można publicznie zamieszczać zdjęcia lub filmy; nie liczą się czysto komunikatory ani samo przechowywanie plików w chmurze."},
  {"question_code": "16.02.71", "question": "Wymień usługę, za pomocą której można prowadzić rozmowy wideo.", "note": "Liczy się nazwa konkretnej usługi lub aplikacji do rozmów wideo, także przeglądarkowej. Nie liczą się ogólne pojęcia (np. „wideorozmowa”) ani sprzęt, np. kamera."},
  {"question_code": "16.03.70", "question": "Wymień postać z gry wideo.", "note": "Liczy się imię lub nazwa postaci fikcyjnej z gry wideo (bohater, potwór, maskotka itd.). Nie liczy się nazwa samej gry ani prawdziwa osoba."}
]
```
