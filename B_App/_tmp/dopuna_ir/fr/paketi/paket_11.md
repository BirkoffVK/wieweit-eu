# Package 11 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "08.03.70", "question": "Cite un travail de jardinage que l'on fait généralement en automne.", "note": "Une seule tâche par réponse, typique de la saison automnale ; les travaux de printemps ou d'été ne comptent pas."},
  {"question_code": "08.04.115", "question": "Cite une chaîne de magasins de meubles qui a des magasins en France ou en Suisse romande.", "note": "Une seule enseigne par réponse, qui possède au moins un point de vente en France, à Monaco ou en Suisse romande ; un fabricant sans magasin ou une enseigne de bricolage ne compte pas."},
  {"question_code": "08.05.70", "question": "Cite un objet qui sert à enlever la poussière, les miettes ou la saleté du sol ou des meubles.", "note": "Ne compte que les objets du ménage utilisés à sec ou avec un peu d'eau pour enlever poussière, miettes ou saleté du sol ou des meubles, pas les produits de nettoyage."},
  {"question_code": "08.05.71", "question": "Cite un produit ou un moyen qui sert à enlever la saleté, le calcaire ou les taches sur les surfaces de la maison.", "note": "Ne compte que les produits ou moyens de nettoyage pour surfaces (sols, carrelage, évier, vitres, WC, baignoire), pas les outils comme balai, aspirateur ou serpillière."},
  {"question_code": "08.06.70", "question": "Cite une épice ou une herbe aromatique qu'on garde sèche ou moulue dans le placard de cuisine.", "note": "Ne compte que les épices et herbes aromatiques vendues séchées ou moulues, pas le sel, le sucre, ni les herbes fraîches achetées au marché."}
]
```
