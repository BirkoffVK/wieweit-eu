# Package 31 – long answer lists for a quiz game (South-East Europe)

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
  {"question_code": "21.04.71", "question": "Numește o plantă care vara stă pe balcon sau pe terasă, iar iarna este adusă în casă sau într-o încăpere ferită de ger.", "note": "Se acceptă plantele în ghiveci din regiune care sunt scoase afară vara și trebuie protejate de ger iarna; plantele de interior care stau tot anul în casă nu se acceptă."},
  {"question_code": "21.05.190", "question": "Numește o cereală din care se poate face pâine sau o fiertură densă (mămăligă, caș).", "note": "Se acceptă cerealele (plantele) din care se face pâine sau mămăligă ori caș; nu se acceptă produse prelucrate din ele, precum făina, grișul sau tăițeii."},
  {"question_code": "21.05.71", "question": "Numește o plantă aromatică folosită la condimentarea mâncărurilor.", "note": "Se acceptă ierburi aromatice proaspete sau uscate din bucătăria regiunii; nu se acceptă legume (ceapă, usturoi) și nici condimente din fructe sau mirodenii exotice (piper, șofran)."},
  {"question_code": "21.06.70", "question": "Numește un fruct cu coajă tare, comestibil, care crește pe un arbore sau pe un arbust.", "note": "Se acceptă fructele cu coajă tare, comestibile, de pe arbori sau arbuști, sălbatice sau cultivate; nu se acceptă semințele de floarea-soarelui sau de dovleac și nici fructele cu pulpă moale."},
  {"question_code": "22.01.70", "question": "Numește un element chimic care se găsește în corpul omenesc.", "note": "Se acceptă doar numele unui element chimic (nu compuși ca apa, sarea sau zahărul); simbolurile chimice nu se acceptă."}
]
```
