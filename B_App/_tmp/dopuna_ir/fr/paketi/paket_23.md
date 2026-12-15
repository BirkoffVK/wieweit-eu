# Package 23 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "15.05.70", "question": "Cite une garniture que l'on met typiquement sur le pain pour le casse-croûte de l'école.", "note": "Seules les garnitures ou tartinades posées sur le pain comptent ; un fruit entier, une boisson ou un gâteau ne comptent pas."},
  {"question_code": "15.05.71", "question": "Cite un jeu qu'on joue pendant la récré dans la cour de l'école.", "note": "Un jeu précis pratiqué dans la cour pendant la récréation ; les cours d'EPS et les jeux vidéo ne comptent pas."},
  {"question_code": "15.06.115", "question": "Cite une friandise de ton enfance (années 70 à 2000) vendue dans au moins deux des pays de la région (France, Monaco, Suisse romande).", "note": "Une friandise qui était vendue dans au moins deux pays de la région (France, Monaco, Suisse romande) et que tu mangeais enfant entre les années 70 et 2000 ; les marques vendues dans un seul pays ne comptent pas."},
  {"question_code": "15.06.71", "question": "Cite une chanson pour enfants chantée à l'école maternelle ou primaire dans les années 70 à 2000 dans au moins deux des pays de la région (France, Monaco, Suisse romande).", "note": "Une chanson pour enfants chantée à l'école maternelle ou primaire pendant les années 70 à 2000 et connue dans au moins deux pays de la région ; les comptines de bébé ne comptent pas."},
  {"question_code": "16.02.70", "question": "Cite une application ou une plateforme sur laquelle on publie des photos ou des vidéos.", "note": "Une application ou plateforme où l'on publie soi-même des photos ou des vidéos ; les simples messageries et les applications de stockage de photos ne comptent pas."}
]
```
