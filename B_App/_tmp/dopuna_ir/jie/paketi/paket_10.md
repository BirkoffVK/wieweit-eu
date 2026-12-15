# Package 10 – long answer lists for a quiz game (South-East Europe)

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
  {"question_code": "07.05.71", "question": "Numește un obiect care se găsește în aproape orice birou.", "note": "Se acceptă obiecte obișnuite din birourile din toată regiunea, inclusiv forma locală. Nu se acceptă piese de mobilier foarte specializate, aparate tehnice rare sau obiecte care apar doar în birouri unice."},
  {"question_code": "07.06.70", "question": "Numește o profesie din domeniul IT.", "note": "Se acceptă profesii din domeniul informaticii și al dezvoltării de software sau de sisteme, în forma locală din orice țară din regiune. Nu se acceptă simple utilizări ale calculatorului, nici denumiri de firme sau produse software."},
  {"question_code": "07.06.71", "question": "Numește o profesie în care se scriu mai ales texte.", "note": "Trebuie să fie o meserie în care munca principală constă în scrierea de texte (presă, literatură, publicitate, documentare); meseriile în care scrisul este doar un detaliu nu se acceptă."},
  {"question_code": "08.02.70", "question": "Numește un ustensil de bucătărie din lemn.", "note": "Trebuie să fie un obiect folosit în bucătărie, făcut din lemn; obiectele din metal, plastic sau sticlă nu se acceptă, iar mobila de bucătărie fără funcție de gătit nu contează."},
  {"question_code": "08.03.70", "question": "Numește o lucrare de grădină pe care o faci de obicei toamna.", "note": "Trebuie să fie o activitate concretă de grădinărit sau de gospodărie a curții, făcută de obicei toamna; activitățile din alte anotimpuri sau fără legătură cu grădina nu se acceptă."}
]
```
