# Package 26 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "17.04.115", "question": "Cite un jour férié légal valable dans au moins deux pays de la région : France, Monaco ou Suisse romande.", "note": "Compte uniquement un jour férié légal reconnu dans au moins deux de ces pays, même si son statut varie selon les cantons suisses ; les fêtes seulement locales ou sans statut de jour férié ne comptent pas."},
  {"question_code": "17.05.70", "question": "Cite une coutume, un plat, une boisson ou un rituel typique du réveillon de la Saint-Sylvestre en France, à Monaco ou en Suisse romande.", "note": "Compte uniquement une coutume, un plat, une boisson ou un rituel lié au 31 décembre ; les lieux et les personnes ne comptent pas."},
  {"question_code": "17.05.71", "question": "Cite un usage ou un rituel qui peut avoir lieu lors d'un mariage en France, à Monaco ou en Suisse romande.", "note": "Un geste, une coutume ou une animation liée au mariage ; les plats, les lieux et les personnes (mariés, témoins, invités) ne comptent pas."},
  {"question_code": "17.06.70", "question": "Cite un aliment ou un plat qui arrive typiquement sur la table en automne en France, à Monaco ou en Suisse romande.", "note": "Un aliment ou un plat typique de la saison d'automne ; les boissons ne comptent pas, et un produit typique d'une autre saison ne compte pas."},
  {"question_code": "18.02.115", "question": "Cite un club de football de France, de Monaco ou de Suisse romande qui joue ou a joué en deuxième ou troisième division de son pays.", "note": "Le club doit avoir joué en Ligue 2, en National, en Challenge League ou en Promotion League (France ou Suisse) ; les clubs qui n'ont joué qu'en première division ne comptent pas."}
]
```
