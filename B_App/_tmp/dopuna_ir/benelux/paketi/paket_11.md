# Package 11 – long answer lists for a quiz game (Benelux)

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
  {"question_code": "08.02.70", "question": "Noem een keukenvoorwerp dat hoofdzakelijk van hout is gemaakt.", "note": "Telt alleen voor keukengerei dat grotendeels van hout is gemaakt; een voorwerp waarvan alleen een handvat van hout is, of een houten meubel, telt niet."},
  {"question_code": "08.03.70", "question": "Noem een tuinklus die je vooral in de herfst doet.", "note": "Telt alleen een tuinwerkzaamheid die typisch in het najaar wordt gedaan; een klus die vooral in de lente of zomer hoort, telt niet."},
  {"question_code": "08.04.205", "question": "Noem een meubelketen of woonwinkelketen die winkels in de Benelux heeft.", "note": "Telt alleen een meubel- of woonketen met winkels in minstens twee van de drie Benelux-landen; één losse winkel of een webwinkel zonder fysieke vestigingen telt niet."},
  {"question_code": "08.05.70", "question": "Noem een voorwerp waarmee je in het huishouden stof, kruimels of vuil van de vloer of van meubels verwijdert.", "note": "Alleen voorwerpen en gereedschap om droog of nat stof, kruimels of vuil weg te halen; geen schoonmaakmiddelen zoals zeep of azijn en geen apparaten zonder die functie."},
  {"question_code": "08.05.71", "question": "Noem een middel waarmee je in het huishouden vuil, kalk of vlekken van oppervlakken verwijdert.", "note": "Alleen schoonmaakmiddelen en producten (geen gereedschap zoals bezem of spons en geen apparaten); ook wat je met water en een bepaalde stof mengt, zoals witte azijn, telt mee."}
]
```
