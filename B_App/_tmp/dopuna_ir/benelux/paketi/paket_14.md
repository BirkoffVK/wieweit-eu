# Package 14 – long answer lists for a quiz game (Benelux)

You are helping with a daily word quiz played in **the Netherlands, Belgium and Luxembourg**. Each question asks the player to **name one thing**
(e.g. "Noem een groente"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Dutch**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (the Netherlands, Belgium and Luxembourg) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **Flemish (Belgian Dutch) word for the same thing** (e.g. paprika / kroot), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Dutch** (standard spelling); everyday wording; names short (as a player would type them).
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
    ["Aubergine"],
    ["Courgette"],
    ["Rode biet", "Kroot"]
  ]
}
```

## Questions

```json
[
  {"question_code": "09.05.206", "question": "Noem een biermerk of biersoort die je in een café of op een terras in Nederland, België of Luxemburg kunt bestellen.", "note": "Telt: een biermerk of een biersoort/-stijl (bijv. bokbier, witbier) die in de Benelux gebrouwen of gedronken wordt. Niet: wijn, frisdrank, sterke drank of alleen het woord \"bier\"."},
  {"question_code": "09.06.205", "question": "Noem een gebak of koekje dat in minstens twee van de Benelux-landen (Nederland, België, Luxemburg) bekend is.", "note": "Elk zoet gebak, koekje of bakproduct telt, mits het in minstens twee van deze drie landen bekend is; hartige hapjes, snoep en chocoladerepen tellen niet."},
  {"question_code": "09.06.206", "question": "Noem een chocoladereep of chocoladetablet die je in minstens twee van de Benelux-landen (Nederland, België, Luxemburg) kunt kopen.", "note": "Alleen een chocoladereep of chocoladetablet telt, geen praline, bonbon of cacaopoeder; het merk moet in minstens twee van deze drie landen verkrijgbaar zijn."},
  {"question_code": "10.01.70", "question": "Noem een bedieningselement in het interieur van een auto waarmee de bestuurder of een passagier iets schakelt of instelt.", "note": "Het element moet binnen in de auto zitten en door de bestuurder of passagier worden bediend om iets aan of uit te zetten of in te stellen; onderdelen buiten de auto of alleen als display (meters) tellen niet."},
  {"question_code": "10.02.70", "question": "Noem een automodel waarvan de naam een dier is.", "note": "Alleen de naam van een automodel telt, geen merk; de naam moet een echt dier (of diersoort) zijn, mét de bekende betekenis van de modelnaam."}
]
```
