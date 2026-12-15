# Package 26 – long answer lists for a quiz game (Benelux)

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
  {"question_code": "17.04.205", "question": "Noem een wettelijke feestdag die in minstens twee van de drie landen (Nederland, België, Luxemburg) geldt.", "note": "Telt: alleen feestdagen die officieel in minstens twee van deze drie landen gelden. Feestdagen die maar in één land gelden, zoals Koningsdag, de Belgische nationale feestdag of de Luxemburgse nationale feestdag, tellen niet."},
  {"question_code": "17.05.70", "question": "Noem iets wat in Nederland, België of Luxemburg typisch bij oudejaarsavond hoort: een gebruik, eten, drinken of ritueel.", "note": "Telt: gebruiken, gerechten, dranken of rituelen die typisch bij oudejaarsavond (31 december) horen in een van de drie landen, ook vuurwerk. Geen plaatsen en geen personen, dus geen namen van presentatoren of artiesten."},
  {"question_code": "17.05.71", "question": "Noem een gebruik of ritueel dat bij een huwelijk in Nederland, België of Luxemburg kan voorkomen.", "note": "Telt elk gebruik of ritueel rond de huwelijksviering, zoals een dans, een handeling of een traditie. Gerechten, plaatsen en personen tellen niet mee."},
  {"question_code": "17.06.70", "question": "Noem een voedingsmiddel of gerecht dat in de herfst typisch op tafel komt in Nederland, België of Luxemburg.", "note": "Telt elk voedingsmiddel of gerecht dat in september, oktober of november typisch wordt gegeten of geoogst. Dranken tellen niet mee."},
  {"question_code": "18.02.205", "question": "Noem een voetbalclub uit Nederland of België die in het tweede of derde niveau van zijn nationale competitie speelt of heeft gespeeld.", "note": "Telt elke club die in het huidige of een vroegere tweede of derde niveau van de Nederlandse of Belgische competitie speelde. Jeugdelftallen en beloftenteams tellen niet mee."}
]
```
