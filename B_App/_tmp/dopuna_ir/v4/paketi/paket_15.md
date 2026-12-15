# Package 15 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "10.04.70", "question": "Wymień rzecz, którą warto mieć w samochodzie na wypadek awarii.", "note": "Liczą się przedmioty i wyposażenie wożone w aucie na wypadek pechowej sytuacji na drodze; nie liczą się paliwo, części do naprawy silnika ani sama usługa pomocy drogowej."},
  {"question_code": "10.06.70", "question": "Wymień urządzenie elektryczne, które stoi w zwykłej kuchni lub jest w niej wbudowane.", "note": "Liczy się sprzęt AGD używany w typowej kuchni domowej; nie liczą się urządzenia kuchenne na gaz, naczynia ani drobne narzędzia nieelektryczne."},
  {"question_code": "10.06.71", "question": "Wymień urządzenie elektryczne, którego używa się do pielęgnacji siebie lub stylizacji włosów.", "note": "Liczy się sprzęt elektryczny do higieny, pielęgnacji i stylizacji ciała lub włosów; nie liczą się kosmetyki, grzebienie, szczotki i suszarki nieelektryczne."},
  {"question_code": "11.02.70", "question": "Wymień narząd wewnętrzny ciała człowieka.", "note": "Liczy się nazwa jednego narządu znajdującego się w ciele człowieka; nie liczą się kości, mięśnie, układy (np. układ krwionośny) ani ogólne określenia typu „organy wewnętrzne”."},
  {"question_code": "11.02.71", "question": "Wymień mięsień w ludzkim ciele.", "note": "Liczy się nazwa pojedynczego mięśnia (może być z określeniem, np. mięsień dwugłowy ramienia); nie liczą się kości, ścięgna, więzadła ani ogólne grupy mięśni."}
]
```
