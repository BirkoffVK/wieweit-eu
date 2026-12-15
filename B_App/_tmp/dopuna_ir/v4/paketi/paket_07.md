# Package 07 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "06.01.71", "question": "Wymień narzędzie, którym wkręca się lub wykręca śruby.", "note": "Liczy się narzędzie ręczne lub elektryczne do wkręcania albo wykręcania śrub i wkrętów; nie liczą się same śruby, wkręty, kołki ani młotki i szczypce."},
  {"question_code": "06.02.70", "question": "Wymień markę elektronarzędzi.", "note": "Liczy się nazwa marki lub producenta elektronarzędzi, nie rodzaj urządzenia ani nazwa konkretnego modelu; ręczne narzędzia bez napędu się nie liczą."},
  {"question_code": "06.02.71", "question": "Wymień maszynę zasilaną prądem lub akumulatorem, którą używa się w ogrodzie.", "note": "Liczy się urządzenie z silnikiem elektrycznym lub akumulatorem do prac w ogrodzie; maszyny spalinowe, ręczne narzędzia bez napędu i sprzęt domowy się nie liczą, a nazwy marek nie są potrzebne."},
  {"question_code": "06.03.70", "question": "Wymień naturalny surowiec z ziemi lub skały, używany w budownictwie.", "note": "Liczy się surowiec naturalny (skała, minerał, ziemia) stosowany w budowie; produkty przetworzone, jak cement, cegła czy wapno palone, się nie liczą."},
  {"question_code": "06.03.71", "question": "Wymień produkt z drewna, który używa się w budownictwie.", "note": "Liczy się wyrób lub materiał z drewna stosowany przy budowie domu (konstrukcja, wykończenie, pokrycie dachu); meble i opał się nie liczą, nazwy marek też nie."}
]
```
