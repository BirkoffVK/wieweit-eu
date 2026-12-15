# Package 33 – long answer lists for a quiz game (France and Monaco)

You are helping with a daily word quiz played in **France and Monaco**. Each question asks the player to **name one thing**
(e.g. "Cite un légume"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **French**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (France and Monaco) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional French word for the same thing** (e.g. pomme de terre / patate), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in French** (standard spelling with accents); everyday wording; names short (as a player would type them).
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
    ["Pomme de terre", "Patate"]
  ]
}
```

## Questions

```json
[
  {"question_code": "22.01.71", "question": "Cite un élément chimique utilisé pour fabriquer des pièces de monnaie ou des bijoux.", "note": "Seul un élément chimique pur compte (or, argent, cuivre…), ni un alliage comme le bronze, le laiton ou l'acier, ni un objet fabriqué."},
  {"question_code": "22.02.70", "question": "Cite un véhicule spatial, une sonde spatiale ou une station spatiale qui a réellement été envoyé dans l'espace.", "note": "Compte un engin, une sonde ou une station effectivement lancé dans l'espace, ni une fusée porteuse, ni un projet abandonné, ni une œuvre de fiction."},
  {"question_code": "22.02.71", "question": "Cite une constellation que l'on peut voir dans le ciel nocturne depuis la France ou la Suisse.", "note": "Compte une constellation reconnue, visible à l'œil nu depuis la France ou la Suisse à un moment de l'année, ni un simple astérisme seul ni une constellation uniquement visible depuis l'hémisphère sud."},
  {"question_code": "22.03.115", "question": "Cite une ancienne unité de mesure de longueur, de poids ou de quantité utilisée en France ou en Suisse romande.", "note": "Ne comptent que les anciennes unités d'avant le système métrique ayant été en usage en France, à Monaco ou en Suisse romande ; le mètre, le litre, le kilogramme et leurs multiples ne comptent pas."},
  {"question_code": "22.03.70", "question": "Cite une unité de physique dont le nom vient d'une personne.", "note": "Compte le nom d'une unité de mesure physique (du Système international ou non) tiré du nom d'un savant, ni un préfixe, ni une grandeur physique, ni une unité qui ne porte pas le nom d'une personne."}
]
```
