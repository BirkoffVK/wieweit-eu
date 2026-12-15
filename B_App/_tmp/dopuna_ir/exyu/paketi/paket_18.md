# Package 18 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "13.03.85", "question": "Navedi kviz ili zabavnu emisiju koja se prikazivala na televiziji na prostoru bivše Jugoslavije.", "note": "Vrijede TV kvizovi i zabavne emisije (uključujući reality i talent-showove) emitirani na televiziji bilo koje zemlje regije, i strani formati ako su se lokalno emitirali. Ne vrijede filmovi, TV serije, dnevnici, radijske emisije ni strane emisije koje se u regiji nikad nisu emitirale."},
  {"question_code": "13.04.70", "question": "Navedi nešto za jelo ili piće što se može kupiti na blagajni kina ili u kiosku.", "note": "Vrijedi hrana ili piće koji se uobičajeno prodaju na blagajni kina ili u kiosku u regiji, kao generički naziv ili kao brend. Ne vrijede obroci iz restorana, proizvodi iz pekare ili samo iz trgovine, ni alkohol."},
  {"question_code": "13.05.85", "question": "Navedi glumca ili glumicu iz zemalja regije koji je poznat iz filmova ili serija, domaćih ili stranih.", "note": "Glumac mora biti rođen u regiji ili biti dio njezine filmske ili TV scene; gosti iz drugih zemalja se ne računaju."},
  {"question_code": "13.06.85", "question": "Navedi kultnu domaću TV seriju s prostora bivše Jugoslavije o kojoj se priča i godinama kasnije.", "note": "Vrijede domaće TV serije (produkcija regije) emitirane na televiziji regije, o kojima se i danas govori. Ne vrijede filmovi, dokumentarci, pojedinačne epizode ni strane serije (npr. Dallas, Bonanza)."},
  {"question_code": "14.01.85", "question": "Navedi pjevača, pjevačicu ili bend s prostora bivše Jugoslavije.", "note": "Vrijedi svaki solo izvođač ili bend čiji je rad vezan uz prostor sedam zemalja regije, bez obzira na jezik pjesama, a ne vrijede izvođači bez ikakve veze s tim prostorom."}
]
```
