# Package 22 – long answer lists for a quiz game (South-East Europe)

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
  {"question_code": "15.04.190", "question": "Numește o jucărie din lemn cu care copiii din această regiune se jucau odinioară.", "note": "Se acceptă jucării din lemn (fabricate sau tradiționale) cu care copiii se jucau în trecut; nu se acceptă jucăriile din plastic sau metal și nici jocurile de societate care nu sunt jucării din lemn."},
  {"question_code": "15.04.191", "question": "Numește o jucărie pentru afară care funcționează fără curent, baterie sau motor.", "note": "Se acceptă jucării pentru afară care nu au nevoie de curent, baterie sau motor; nu se acceptă jucăriile electrice, cu baterii sau cu motor, nici sporturile cu echipament de competiție."},
  {"question_code": "15.05.70", "question": "Numește un aliment care se pune de obicei pe pâinea pentru gustarea de la școală.", "note": "Se acceptă doar alimentele care se pun pe pâine sau pe felia de pâine (unt, brânză, carne, gem, miere, ouă etc.); nu se acceptă pâinea în sine, băuturile, fructele întregi sau mâncărurile gătite (ciorbe, paste)."},
  {"question_code": "15.05.71", "question": "Numește un joc pe care copiii îl joacă în pauza mare, pe curtea școlii.", "note": "Se acceptă jocuri de curte sau de clasă jucate în pauză, în oricare dintre cele cinci țări; nu se acceptă sporturi din orele de educație fizică sau jocuri pe telefon/calculator."},
  {"question_code": "15.06.190", "question": "Numește o dulciură din copilăria ta (anii '70–'00) care s-a vândut în cel puțin două dintre țările regiunii.", "note": "Se acceptă dulciuri, ciocolată, gumă sau bomboane vândute în anii 1970–2000 în cel puțin două țări ale regiunii; nu se acceptă băuturi, înghețată sau produse vândute doar într-o singură țară."}
]
```
