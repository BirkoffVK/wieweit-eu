# Package 19 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "13.02.70", "question": "Cite un personnage de livre pour enfants, de conte pour enfants ou de série pour enfants.", "note": "Compte les personnages de livres, contes audio, séries et bandes dessinées destinés aux enfants, y compris les dessins animés ; les personnages de films ou de séries pour adultes ne comptent pas."},
  {"question_code": "13.03.115", "question": "Cite une émission de jeux ou de quiz diffusée à la télévision en France, à Monaco ou en Suisse romande.", "note": "Comptent toutes les émissions dont le jeu, le quiz ou le concours est l'élément central et qui ont été diffusées à la télévision en France, à Monaco ou en Suisse romande; les talk-shows et les magazines ne comptent pas."},
  {"question_code": "13.04.70", "question": "Cite quelque chose à manger ou à boire qu'on peut acheter au guichet ou au kiosque d'un cinéma.", "note": "Comptent tous les aliments et boissons vendus au cinéma (guichet, kiosque ou buvette); les produits achetés au supermarché ou dans un restaurant voisin ne comptent pas."},
  {"question_code": "13.05.115", "question": "Cite un acteur ou une actrice né(e) en France, à Monaco ou en Suisse romande.", "note": "Né(e) en France (Corse comprise), à Monaco ou en Suisse romande ; un seul nom par réponse."},
  {"question_code": "13.06.115", "question": "Cite une série télévisée de culte produite en France, à Monaco ou en Suisse romande, dont on parle encore des années plus tard.", "note": "Comptent uniquement les fictions télévisées (pas les films ni les émissions) qui ont marqué la télévision en France, à Monaco ou en Suisse romande et dont on parle encore aujourd'hui."}
]
```
