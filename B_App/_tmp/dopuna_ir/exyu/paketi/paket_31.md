# Package 31 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "21.05.85", "question": "Navedi žitaricu od koje se može napraviti kruh ili kaša.", "note": "Vrijede nazivi žitarica (biljke ili zrna) od kojih se peče kruh ili kuha kaša; ne vrijede brašno, pahuljice, kruh, žganci ni druga gotova jela. Heljda vrijedi jer je pseudožitarica koja se u regiji koristi kao žitarica."},
  {"question_code": "21.06.70", "question": "Navedi jestivi orah koji raste na drvetu ili grmu.", "note": "Vrijede jestivi plodovi s tvrdom ljuskom koji rastu na drvetu ili grmu (uključujući kokos); ne vrijede kikiriki (raste pod zemljom), sjemenke (suncokret, bundeva), koštičavo voće (šljiva, breskva) ni plodovi koji rastu na zemlji."},
  {"question_code": "22.01.70", "question": "Navedi kemijski element koji se nalazi u ljudskom tijelu.", "note": "Vrijede nazivi kemijskih elemenata (ne spojevi poput vode, soli ili ugljikovog dioksida) koji su dokazano prisutni u ljudskom tijelu, uključujući tragove; ne vrijede izotopi ni elementi koji u tijelu nisu prisutni."},
  {"question_code": "22.01.71", "question": "Navedi kemijski element od kojeg se izrađuju kovanice ili nakit.", "note": "Vrijede samo čisti kemijski elementi koji se stvarno koriste za kovanice ili nakit. Ne vrijede legure (bronca, mjed, bijelo zlato), spojevi (kuhinjska sol) ni materijali koji nisu elementi (staklo, keramika)."},
  {"question_code": "22.02.70", "question": "Navedi svemirsku letjelicu, sondu ili svemirsku stanicu koja je doista lansirana u svemir.", "note": "Vrijede stvarno lansirane letjelice, sonde, svemirske stanice i sateliti. Ne vrijede planirane ili otkazane misije, nelansirani prototipovi, same rakete nosači bez letjelice te izmišljene letjelice iz filmova i igara."}
]
```
