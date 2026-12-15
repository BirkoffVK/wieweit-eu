# Package 04 – long answer lists for a quiz game (Central Europe)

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
  {"question_code": "04.01.71", "question": "Wymień jezioro otoczone wysokimi górami.", "note": "Liczy się jezioro, staw lub zbiornik w górach, otoczony szczytami, w Polsce, Czechach lub na Słowacji; jeziora nizinne (np. Balaton) nie liczą się."},
  {"question_code": "04.03.160", "question": "Wymień wyspę na Adriatyku lub Bałtyku, do której nie prowadzi most ani grobla.", "note": "Liczy się wyspa na Adriatyku lub Bałtyku, do której dociera się promem lub samolotem; wyspy połączone mostem lub groblą (np. Krk, Pag, Čiovo, Ugljan, Murter) oraz wyspy na innych morzach nie liczą się."},
  {"question_code": "04.04.160", "question": "Wymień średniogórskie pasmo (nie wysokie góry alpejskie) w Polsce, Czechach, na Słowacji lub na Węgrzech.", "note": "Liczy się pasmo niższych lub średnich gór w którymkolwiek kraju regionu; wysokie góry alpejskie, np. Tatry Wysokie, nie liczą się."},
  {"question_code": "04.04.161", "question": "Wymień drzewo, które rośnie w lasach w Polsce, Czechach, na Słowacji lub Węgrzech.", "note": "Liczy się drzewo leśne (rodzime lub powszechnie sadzone w lasach) w którymkolwiek kraju regionu; krzewy oraz drzewa owocowe rosnące w sadach nie liczą się."},
  {"question_code": "04.05.70", "question": "Wymień dziko żyjące zwierzę, które występuje w parku narodowym w tym regionie.", "note": "Liczy się dziko żyjące zwierzę występujące w parku narodowym w Polsce, Czechach, na Słowacji lub na Węgrzech; nie liczą się zwierzęta domowe, hodowlane ani zoo."}
]
```
