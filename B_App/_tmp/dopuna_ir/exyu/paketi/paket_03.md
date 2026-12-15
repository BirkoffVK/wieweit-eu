# Package 03 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "03.04.85", "question": "Navedi zračnu luku na prostoru bivše Jugoslavije iz koje polijeću redovni letovi.", "note": "Vrijedi zračna luka na prostoru bivše Jugoslavije (uključujući Kosovo) s redovnim putničkim linijskim letovima; ne vrijedi zračna luka samo za čarter, vojne ili opće zrakoplovstvo, niti zatvorena zračna luka."},
  {"question_code": "03.05.71", "question": "Navedi kartu ili pretplatu kojom se smije voziti u javnom gradskom prijevozu.", "note": "Vrijedi karta ili pretplata za gradski ili lokalni javni prijevoz (jednokratna, dnevna, mjesečna, godišnja, učenička, studentska, umirovljenička) u bilo kojoj zemlji regije. Ne vrijedi: vožnja bez karte, sama vrsta prijevoza (tramvaj, autobus, metro), međugradska karta za vlak ili autobus, opća Interrail putovnica."},
  {"question_code": "03.06.85", "question": "Navedi grad ili mjesto na prostoru bivše Jugoslavije koje ima luku (morsku ili riječnu).", "note": "Vrijedi naselje s morskom ili riječnom lukom ili pristaništem za brodove na području regije. Ne vrijedi: naselje bez luke, zračna luka, jezersko mjesto bez riječne luke, luka bez naselja (otok, rt, ušće)."},
  {"question_code": "03.06.86", "question": "Navedi poznati most na prostoru bivše Jugoslavije.", "note": "Vrijedi most (cestovni, željeznički ili pješački) na području regije koji ima ime i poznat je po imenu, povijesti ili izgledu. Ne vrijedi: nepoznati lokalni most bez imena, most izvan regije (npr. mostovi preko Rajne), nasip, brana, tunel."},
  {"question_code": "04.01.70", "question": "Navedi jezero na kojem se ljeti može dobro kupati.", "note": "Vrijedi jezero na području regije na kojem je kupanje ljeti dopušteno i uobičajeno (uređene plaže ili kupališta). Ne vrijedi: more, rijeka, bazen, izvor, jezero gdje je kupanje zabranjeno (npr. nacionalni park Plitvice)."}
]
```
