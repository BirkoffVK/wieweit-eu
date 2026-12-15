# Package 02 – long answer lists for a quiz game (former Yugoslavia region)

You are helping with a daily word quiz played in **Croatia, Serbia, Bosnia and Herzegovina, Slovenia, Montenegro, North Macedonia and Kosovo**.
Each question asks the player to **name one thing** (e.g. "Navedi neko povrće"). The player types one answer. Every correct answer counts,
and **the rarer a correct answer, the more it scores**. So the game needs, for each question, the **longest possible list of correct answers** –
not only the obvious ones, but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Croatian**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of the seven countries (regional dishes, local brands,
   local customs, music, sport, nature…) – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **Serbian or Bosnian word or form for the same thing** (e.g. rajčica / paradajz, mrkva / šargarepa,
   ekavian forms like mleko / mlijeko), common abbreviation. Latin script only, no Cyrillic. No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Croatian** (Latin script with č, ć, š, ž, đ); everyday wording; names short (as a player would type them).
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
    ["Mrkva", "Šargarepa"],
    ["Rajčica", "Paradajz"],
    ["Patlidžan"]
  ]
}
```

## Questions

```json
[
  {"question_code": "02.01.85", "question": "Navedi grad ili mjesto koje leži na Savi ili na Dunavu.", "note": "Vrijedi grad ili mjesto koje izravno leži na obali Save ili Dunava unutar regije Ex-Yu. Ne vrijede gradovi samo u blizini rijeke, gradovi na drugim rijekama (Drava, Morava, Tisa, Kupa) niti gradovi na Dunavu izvan regije, npr. u Mađarskoj, Austriji ili Bugarskoj."},
  {"question_code": "02.02.85", "question": "Navedi grad ili mjesto na prostoru bivše Jugoslavije koje leži na obali jezera.", "note": "Vrijedi grad ili mjesto u bivšoj Jugoslaviji (uključujući Sloveniju, Sjevernu Makedoniju i Kosovo) koje izravno leži na obali jezera. Ne vrijede gradovi uz more ili rijeku, mjesta u blizini jezera bez obale te jezera izvan bivše Jugoslavije, npr. Pogradec u Albaniji."},
  {"question_code": "02.04.70", "question": "Navedi mediteranski otok na kojem se nalazi ili se nalazio vulkan.", "note": "Vrijedi svaki mediteranski otok (uključujući Jadran i Egejsko more) na kojem je vulkan aktivan ili ugašen; ne vrijedi kopneni vulkan (npr. Vezuv) ni otok bez vulkana na njemu."},
  {"question_code": "02.04.71", "question": "Navedi mediteranski otok na koji se može doći trajektom.", "note": "Vrijedi svaki mediteranski otok (Jadran, Egejsko, Tirensko ili Balearsko more) s redovnom trajektnom linijom za putnike ili vozila; ne vrijedi otok do kojeg se dolazi samo izletničkim brodom, niti kopneno mjesto."},
  {"question_code": "02.06.85", "question": "Navedi grad ili mjesto na prostoru bivše Jugoslavije koje leži na državnoj granici.", "note": "Vrijedi grad ili naselje na prostoru bivše Jugoslavije (uključujući Kosovo) koje leži izravno na državnoj granici, npr. uz granični rijeku; ne vrijedi grad koji je samo blizu granice (npr. Zagreb, Ljubljana)."}
]
```
