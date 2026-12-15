# Package 16 – long answer lists for a quiz game (South-East Europe)

You are helping with a daily word quiz played in **Romania, Moldova, Bulgaria, Greece and Albania**. Each question asks the player to **name one thing**
(e.g. "Numește o legumă"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Romanian**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (Romania, Moldova, Bulgaria, Greece and Albania) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional or Moldovan word for the same thing** (e.g. roșie / pătlăgea roșie), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Romanian** (standard spelling with ă, â, î, ș, ț); everyday wording; names short (as a player would type them).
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
    ["Vânătă"],
    ["Dovlecel"],
    ["Roșie", "Pătlăgea roșie"]
  ]
}
```

## Questions

```json
[
  {"question_code": "11.03.71", "question": "Numește o parte a corpului sau un organ pentru care există un medic specialist propriu.", "note": "Trebuie să fie o parte a corpului sau un organ care dă numele unui specialist sau are un specialist dedicat; nu se acceptă boli, sisteme întregi sau sânge."},
  {"question_code": "11.04.190", "question": "Numește o plantă medicinală care crește sălbatic în munții din această regiune.", "note": "Se acceptă plante medicinale care cresc natural în munții regiunii (Carpați, Balcani, Stara Planina, Rila, Pind, Rodope, Alpii Albanezi etc.); nu se acceptă plante doar cultivate în grădină sau arbori fără folosire medicinală."},
  {"question_code": "11.04.70", "question": "Numește o plantă medicinală care se găsește în grădina de ierburi.", "note": "Se acceptă plante cultivate sau crescute în grădinile de plante aromatice și medicinale, cu folosire medicinală cunoscută; nu se acceptă otrăvuri și legume fără rol medicinal."},
  {"question_code": "11.05.70", "question": "Numește o parte a corpului care se accidentează des în timpul sportului.", "note": "Se acceptă părți ale corpului sau structuri ale acestora (tendoane, ligamente, articulații) care se accidentează frecvent în sport; nu se acceptă boli, organe interne sau întregul corp."},
  {"question_code": "11.06.70", "question": "Numește o plantă din care se extrag substanțe pentru creme, săpunuri, șampoane sau uleiuri de baie.", "note": "Se acceptă plante sau părți vegetale (inclusiv uleiuri și extracte vegetale, rășini) folosite în cosmetice, săpunuri, șampoane sau băi; nu se acceptă ingrediente chimice, de origine animală sau produse fără origine vegetală."}
]
```
