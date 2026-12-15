# Package 18 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "12.05.71", "question": "Cite un sac que l'on porte surtout à la main.", "note": "Ne comptent que les sacs que l'on tient principalement à la main ; les sacs à dos et les sacs portés en bandoulière ne comptent pas."},
  {"question_code": "12.06.115", "question": "Cite un couvre-chef que les gens portent au quotidien ou pendant leurs loisirs.", "note": "Ne comptent que les couvre-chefs portés au quotidien ou pendant les loisirs (sport, randonnée, neige, vélo, plage) ; les coiffes de travail ou de cérémonie ne comptent pas."},
  {"question_code": "13.01.115", "question": "Cite un détective ou commissaire de fiction (livre, film ou série) dont les enquêtes se déroulent en France, à Monaco ou en Suisse romande.", "note": "Personnage fictif dont les enquêtes se déroulent en France, à Monaco ou en Suisse romande (livre, film ou série)."},
  {"question_code": "13.01.116", "question": "Cite un auteur de romans policiers né en France, à Monaco ou en Suisse romande, ou qui y a vécu.", "note": "Compte les auteurs de polars ou de romans policiers nés ou ayant vécu en France, à Monaco ou en Suisse romande ; les auteurs d'autres pays ne comptent pas, même s'ils écrivent en français."},
  {"question_code": "13.02.115", "question": "Cite un auteur ou une autrice de livres pour enfants né(e) en France, à Monaco ou en Suisse romande, ou qui y a vécu.", "note": "Comptent uniquement les auteurs ou autrices de livres pour enfants (un illustrateur seul ne compte pas) nés ou ayant vécu en France, à Monaco ou en Suisse romande."}
]
```
