# Package 27 – long answer lists for a quiz game (Benelux)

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
  {"question_code": "18.03.205", "question": "Noem een voetbalstadion in Nederland, België of Luxemburg dat naar een bedrijf, merk of sponsor is genoemd.", "note": "Telt elk voetbalstadion dat officieel of in de volksmond naar een bedrijf, merk of sponsor is vernoemd. Stadions die naar een persoon, plaats of provincie zijn genoemd, tellen niet mee."},
  {"question_code": "18.04.205", "question": "Noem een speler die bij een WK-eindronde minstens één wedstrijd heeft gespeeld voor Nederland of België.", "note": "Telt elke speler die op een WK-eindtoernooi minstens één wedstrijd voor het Nederlands of Belgisch elftal heeft gespeeld, ook als hij als invaller kwam; kwalificatiewedstrijden en oefeninterlands tellen niet, en Luxemburg heeft nog nooit een WK-eindronde gehaald, dus daar komen geen antwoorden vandaan."},
  {"question_code": "19.01.70", "question": "Noem een olympische zomersport waarbij met een bal wordt gespeeld.", "note": "Telt elke sport die op de Olympische Zomerspelen is of was en waarbij een bal of balletje wordt gebruikt, ook als die sport nu niet op het programma staat; sporten zonder bal, zoals badminton, tellen niet."},
  {"question_code": "19.02.205", "question": "Noem een wintersport waarbij je ski's aan je voeten hebt.", "note": "Telt elke sport op sneeuw waarbij je met twee ski's aan je voeten glijdt of rijdt; snowboarden telt niet, want daar heb je één plank onder, en sporten zonder ski's, zoals sleeën of bobsleeën, tellen ook niet."},
  {"question_code": "19.02.70", "question": "Noem een wintersport die op ijs wordt beoefend.", "note": "Telt elke wintersport die op ijs of op een ijsbaan wordt beoefend, ook als het gaat om een ijsbaan voor bobsleeën of rodelen; sporten op sneeuw of op grasland tellen niet."}
]
```
