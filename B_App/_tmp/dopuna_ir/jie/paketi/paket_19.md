# Package 19 – long answer lists for a quiz game (South-East Europe)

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
  {"question_code": "13.03.190", "question": "Numește un quiz sau o emisiune de divertisment la televizor care a fost difuzată în această regiune.", "note": "Contează show-uri de tip quiz sau joc difuzate la televiziune în România, Republica Moldova, Bulgaria, Grecia sau Albania; formatele străine contează doar dacă au fost difuzate local sub acest nume."},
  {"question_code": "13.04.70", "question": "Numește ceva de mâncat sau de băut pe care îl poți cumpăra la casa de bilete a cinematografului sau de la un chioșc din această regiune.", "note": "Contează produse vândute de obicei la cinema sau la chioșc în România, Republica Moldova, Bulgaria, Grecia sau Albania; nu contează mâncarea din restaurant sau de acasă."},
  {"question_code": "13.05.190", "question": "Numește un actor sau un regizor de film născut în Grecia, România, Bulgaria, Albania sau Republica Moldova.", "note": "Persoană născută într-una dintre aceste țări și cunoscută din filme."},
  {"question_code": "13.06.190", "question": "Numește o serie TV din această regiune care are statut de cult – despre care se mai vorbește și ani mai târziu.", "note": "Contează seriale TV produse sau difuzate în România, Republica Moldova, Bulgaria, Grecia sau Albania, care au devenit cult în țara lor; nu contează filmele de cinema și serialele străine care nu au devenit populare local."},
  {"question_code": "14.02.190", "question": "Numește un instrument tradițional popular din această regiune.", "note": "Conta orice instrument muzical tradițional popular din România, Republica Moldova, Bulgaria, Grecia sau Albania; nu contau instrumentele clasice sau moderne (pian, chitară electrică, saxofon)."}
]
```
