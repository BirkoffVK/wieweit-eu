# Package 11 – long answer lists for a quiz game (South-East Europe)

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
  {"question_code": "08.05.70", "question": "Numește un obiect cu care se îndepărtează praful, firimiturile sau murdăria de pe podea ori de pe mobilier în gospodărie.", "note": "Se acceptă obiecte și unelte de curățenie (mături, aspiratoare, cârpe, perii) pentru praf, firimituri sau murdărie de pe podea și mobilier; produsele chimice de curățat nu se acceptă (vezi întrebarea 08.05.02)."},
  {"question_code": "08.05.71", "question": "Numește un produs de curățat cu care se îndepărtează murdăria, calcarul sau petele de pe suprafețe în gospodărie.", "note": "Se acceptă detergenți, substanțe și produse de curățat pentru suprafețe, calcar sau pete (mărci sau remedii casnice); uneltele de curățenie (mătură, cârpă, perie) nu se acceptă (vezi întrebarea 08.05.01) și nici produsele de igienă personală."},
  {"question_code": "08.06.70", "question": "Numește un condiment sau o plantă aromatică uscată ori măcinată pe care o ții în debara sau în cămară.", "note": "Se acceptă condimente și ierburi aromatice uscate sau măcinate, care se țin în cămară; ierburile proaspete din frigider și amestecurile comerciale de condimente nu se acceptă."},
  {"question_code": "08.06.71", "question": "Numește un condiment care se găsește de obicei în cozonac, turtă dulce sau alte prăjituri de Crăciun.", "note": "Se acceptă condimente și arome folosite în mod obișnuit în prăjiturile și pâinile de sărbători (Crăciun, Paști, turtă dulce); condimentele de bucătărie salată sau de carne (piper, oregano, cimbru) nu se acceptă."},
  {"question_code": "09.01.190", "question": "Numește un tip de pâine sau de produs de panificație care se vinde la brutărie în cel puțin două țări din această regiune.", "note": "Se acceptă tipuri concrete de pâine sau produse de panificație (inclusiv prăjituri și plăcinte de brutărie) vândute la brutărie în cel puțin una dintre țările regiunii; nu se acceptă termenul generic „pâine” și nici ingrediente."}
]
```
