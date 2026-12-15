# Package 24 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "16.06.70", "question": "Navedi uređaj u stanu ili kući koji se može daljinski upravljati putem WLAN-a ili aplikacije.", "note": "Vrijede uređaji u stanu ili kući koji se mogu upravljati preko WLAN-a, interneta ili aplikacije (pametni dom). Ne vrijede: uređaji koji se upravljaju isključivo infracrvenim daljinskim upravljačem, uređaji izvan stana ili kuće (automobil, kosilica u vrtu) i uređaji kojima se upravlja samo fizički ili kabelom."},
  {"question_code": "17.01.71", "question": "Navedi lik ili simbol iz adventskog ili nikolinskog vremena koji postoji u zemljama bivše Jugoslavije.", "note": "Vrijedi lik ili simbol vezan uz advent, blagdan sv. Nikole (6. 12.) ili prosinačko darivanje djece. Ne vrijedi: sam datum blagdana, opći božićni simboli (jaslice, bor), hrana."},
  {"question_code": "17.01.85", "question": "Navedi jelo ili piće koje se tradicionalno priprema za blagdane (Božić, Uskrs, Bajram …) na prostoru bivše Jugoslavije.", "note": "Vrijede jela i pića koja se tradicionalno pripremaju za blagdane i prisutna su u tradiciji barem jednog naroda regije, uključujući regionalna jela. Ne vrijede: svakodnevna jela, jela vezana uz druge prigode (npr. svadbe) i jela tipična samo za druge zemlje (npr. pečeni puran za Dan zahvalnosti)."},
  {"question_code": "17.02.85", "question": "Navedi grad ili mjesto na prostoru bivše Jugoslavije poznato po karnevalu ili maškarama.", "note": "Vrijedi grad ili mjesto koji se stvarno povezuje s karnevalom, fašnikom, maškarama ili kurentovanjem. Ne vrijedi: pokladna jela, pojedinačne maškare bez vezanja uz grad, mjesta izvan regije."},
  {"question_code": "17.04.85", "question": "Navedi praznik ili blagdan koji je neradni dan u barem dvjema zemljama bivše Jugoslavije.", "note": "Vrijedi zakonski neradni dan u barem dvjema zemljama regije (uključujući Kosovo i Sjevernu Makedoniju). Ne vrijedi: praznik samo jedne države (npr. Dan državnosti, Dan pobjede), neslužbeni dani, školski praznici."}
]
```
