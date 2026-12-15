# Package 33 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "22.06.85", "question": "Navedi geometrijsko tijelo.", "note": "Trodimenzionalni oblik u prostoru omeđen plohama (ne ravni lik poput kvadrata ili kruga)."},
  {"question_code": "23.01.85", "question": "Navedi političara koji je bio predsjednik države ili predsjednik vlade Jugoslavije ili neke od zemalja nastalih nakon nje.", "note": "Vrijedi: osoba koja je bila predsjednik države ili predsjednik vlade (premijer) Kraljevine Jugoslavije, SFRJ ili Savezne Republike Jugoslavije/SCG, ili predsjednik države ili premijer neke od nasljednih država (Hrvatska, Slovenija, BiH, Srbija, Crna Gora, Sjeverna Makedonija, Kosovo). Ne vrijedi: čelnici republika unutar SFRJ i pokrajina (npr. predsjednik Izvršnog vijeća SR Srbije); čelnici stranaka bez državne funkcije; ministri i ostali dužnosnici."},
  {"question_code": "23.02.70", "question": "Navedi umjetničku ili kulturnu epohu (stil, pokret ili razdoblje iz umjetnosti, arhitekture ili književnosti).", "note": "Vrijedi naziv stila, pokreta ili razdoblja iz likovne umjetnosti, arhitekture ili književnosti koji je poznat u regiji. Ne vrijede pojedinačni umjetnici, djela, arhitekti, pisci ni općeniti pojmovi bez konkretnog razdoblja (npr. „umjetnost“ ili „moderna“ bez oznake)."},
  {"question_code": "23.04.85", "question": "Navedi vladara (kralja, cara, kneza, bana ili despota) koji je vladao na prostoru bivše Jugoslavije.", "note": "Vrijedi vladar s navedenom titulom (kralj, car, knez, ban, despot ili istoznačna titula) čija je vlast obuhvaćala barem dio današnjih država bivše Jugoslavije. Ne vrijede predsjednici, ministri, vladike, hercezi ni vladari čija je vlast bila isključivo izvan regije."},
  {"question_code": "23.04.86", "question": "Navedi poznatu povijesnu ženu s prostora bivše Jugoslavije.", "note": "Vrijedi povijesna žena (vladarica, kraljica, književnica, umjetnica, znanstvenica, borkinja i sl.) koja je živjela ili djelovala na području današnjih država bivše Jugoslavije. Ne vrijede žive osobe, likovi iz mitologije ni književnosti te žene bez veze s ovom regijom."}
]
```
