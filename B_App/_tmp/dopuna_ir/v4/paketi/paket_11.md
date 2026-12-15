# Package 11 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "08.04.160", "question": "Wymień sieć sklepów z meblami lub wyposażeniem wnętrz, która ma sklepy w naszym regionie (Polska, Czechy, Słowacja, Węgry).", "note": "Liczy się sieć sklepów z meblami lub wyposażeniem domu, która ma co najmniej jeden sklep w jednym z krajów regionu; pojedyncze sklepy bez sieci oraz sklepy spożywcze lub odzieżowe się nie liczą."},
  {"question_code": "08.05.70", "question": "Wymień przedmiot, którym w gospodarstwie domowym usuwa się kurz, okruszki lub brud z podłogi albo mebli.", "note": "Liczy się przedmiot lub urządzenie do sprzątania na sucho (także elektryczne); nie liczą się środki chemiczne do czyszczenia ani sama czynność (np. \"sprzątać\")."},
  {"question_code": "08.05.71", "question": "Wymień środek lub przedmiot, którym w gospodarstwie domowym usuwa się brud, kamień lub plamy z powierzchni.", "note": "Liczy się domowy środek czyszczący, składnik lub narzędzie do szorowania; nie liczy się sama czynność ani zwykła woda bez dodatków."},
  {"question_code": "08.06.70", "question": "Wymień przyprawę lub zioło, które w spiżarni trzyma się suszone lub mielone.", "note": "Liczy się przyprawa lub zioło w postaci suszonej lub mielonej; nie liczą się świeże zioła, warzywa ani sól i cukier."},
  {"question_code": "08.06.71", "question": "Wymień przyprawę, która typowo znajduje się w świątecznych wypiekach, np. piernikach lub pierniczkach.", "note": "Liczy się przyprawa typowa dla świątecznych wypieków w regionie (pierniki, perník, mézeskalács, vánočka); nie liczą się cukier, miód, kakao ani sama nazwa wypieku."}
]
```
