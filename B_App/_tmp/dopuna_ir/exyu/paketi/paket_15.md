# Package 15 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "11.03.85", "question": "Navedi liječničku specijalnost (vrstu liječnika specijalista).", "note": "Vrijedi naziv medicinske specijalnosti ili liječnika specijalista koji je poznat u regiji (u jednini, muškom rodu, ili naziv grane). Ne vrijede bolesti, lijekovi, dijelovi tijela, nemedicinska zanimanja (fizioterapeut, medicinska sestra) ni opći pojmovi poput liječnik."},
  {"question_code": "11.04.70", "question": "Navedi ljekovitu biljku koju možeš naći u vrtu s ljekovitim biljem.", "note": "Vrijede ljekovite i začinske biljke koje se uobičajeno uzgajaju u vrtu s biljem. Ne vrijede povrće, voće, drveće ni ukrasno cvijeće bez ljekovite ili začinske namjene."},
  {"question_code": "11.04.85", "question": "Navedi ljekovitu biljku koja raste u planinama na prostoru bivše Jugoslavije.", "note": "Vrijede ljekovite biljke koje divlje rastu u planinama regije (Slovenija, Hrvatska, BiH, Srbija, Crna Gora, Sjeverna Makedonija, Kosovo). Ne vrijede uzgajane biljke, biljke koje rastu samo u nizinama i biljke koje rastu samo izvan regije."},
  {"question_code": "11.05.70", "question": "Navedi dio tijela koji se pri sportu posebno često ozljeđuje.", "note": "Vrijede dijelovi tijela (zglobovi, kosti, mišići, tetive) koji se često ozljeđuju u sportu. Ne vrijede same ozljede ni bolesti (npr. uganuće, prijelom), sportski rekviziti ni organi koji se rijetko ozljeđuju u sportu."},
  {"question_code": "11.06.70", "question": "Navedi biljku iz koje se dobivaju tvari za kreme, sapune, šampone ili dodatke kupki.", "note": "Vrijede biljke ili njihovi dijelovi čiji se sastojci, ekstrakti ili ulja koriste u kozmetici, njezi i kupkama. Ne vrijede gotovi proizvodi ni marke, sintetički sastojci, biljke koje se koriste samo kao hrana i lijekovi bez kozmetičke primjene."}
]
```
