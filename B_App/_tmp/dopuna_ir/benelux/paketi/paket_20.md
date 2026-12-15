# Package 20 – long answer lists for a quiz game (Benelux)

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
  {"question_code": "13.06.205", "question": "Noem een Nederlandse, Vlaamse of Luxemburgse tv-serie met cultstatus – een waar men ook jaren later nog over praat.", "note": "Telt elke tv-serie die in Nederland, België of Luxemburg is gemaakt of uitgezonden en die ook nu nog bekend is en besproken wordt; buitenlandse series en films tellen niet, en series die alleen in Duitsland, Oostenrijk of Zwitserland zijn gemaakt, ook niet."},
  {"question_code": "14.01.205", "question": "Noem een band of solo-artiest uit de Benelux die overwegend zingt in de landstaal van zijn eigen land (Nederlands, Frans, Duits of Luxemburgs).", "note": "Telt alleen als de artiest of band uit de Benelux komt en overwegend in de landstaal van zijn eigen land zingt. Artiesten die hoofdzakelijk Engels zingen tellen niet mee, en een enkel nummer in een andere taal maakt het niet ongeldig."},
  {"question_code": "14.02.205", "question": "Noem een traditioneel volksmuziekinstrument uit de Benelux (Nederland, België of Luxemburg).", "note": "Telt alleen als het instrument traditioneel in de volksmuziek van Nederland, België of Luxemburg werd of wordt gebruikt. Moderne instrumenten zoals elektrische gitaar of synthesizer tellen niet mee, en zang telt niet als instrument."},
  {"question_code": "14.02.71", "question": "Noem een muziekinstrument waarvan de snaren worden getokkeld.", "note": "Telt alleen als de snaren met de vingers, een plectrum of een soortgelijk hulpmiddel worden getokkeld. Instrumenten waarvan de snaren worden aangeslagen (zoals de piano) of gestreken (zoals de viool) tellen niet mee."},
  {"question_code": "14.03.70", "question": "Noem een muziekgenre dat zijn oorsprong heeft in de Verenigde Staten.", "note": "Telt alleen als het genre aantoonbaar in de Verenigde Staten is ontstaan. Genres die vooral uit het Verenigd Koninkrijk, Jamaica of Cuba komen, tellen niet mee, en een latere ontwikkeling elders telt alleen als de basis in de VS ligt."}
]
```
