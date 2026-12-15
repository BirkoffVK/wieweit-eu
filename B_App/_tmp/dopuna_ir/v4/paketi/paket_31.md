# Package 31 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "21.05.71", "question": "Wymień zioło kuchenne, którego używa się do przyprawiania potraw.", "note": "Liczy się roślina zielna lub jej liście, używane w kuchni jako przyprawa (także suszone); nie liczą się przyprawy z nasion lub korzeni, jak pieprz, kminek czy imbir, ani warzywa."},
  {"question_code": "21.06.70", "question": "Wymień orzech, który rośnie na drzewie lub krzewie.", "note": "Liczy się orzech lub owoc orzechopodobny, który w regionie rośnie na drzewie lub krzewie i jest jadalny; nie liczą się orzeszki ziemne (rosną pod ziemią) ani pestki owoców, np. wiśni czy śliwki."},
  {"question_code": "22.01.70", "question": "Wymień pierwiastek chemiczny, który występuje w ludzkim organizmie.", "note": "Liczy się każdy pierwiastek chemiczny obecny w ludzkim organizmie (także w śladowych ilościach); nie liczą się związki chemiczne, np. woda czy sól kuchenna, ani pierwiastki, których w organizmie nie ma."},
  {"question_code": "22.02.70", "question": "Wymień statek kosmiczny, sondę lub stację kosmiczną, która faktycznie została wystrzelona w kosmos.", "note": "Liczy się obiekt, który rzeczywiście poleciał w kosmos (satelita, sonda, statek, stacja, teleskop kosmiczny); projekty, modele i same rakiety nośne się nie liczą."},
  {"question_code": "22.02.71", "question": "Wymień konstelację, którą można zobaczyć na nocnym niebie z Europy Środkowej.", "note": "Liczy się tylko konstelacja (gwiazdozbiór) widoczna choć częściowo nad horyzontem z Europy Środkowej w którejś porze roku; asteryzmy (np. Wielki Wóz) są aliasem konstelacji, a pojedyncze gwiazdy się nie liczą."}
]
```
