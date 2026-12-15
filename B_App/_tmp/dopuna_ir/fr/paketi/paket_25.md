# Package 25 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "16.05.70", "question": "Cite un service de streaming vidéo sur lequel on peut regarder des films ou des séries sur Internet.", "note": "Compte uniquement les services accessibles sur Internet (site ou application) qui proposent des films ou des séries ; ne comptent pas les chaînes de télévision diffusées seulement par antenne ou par câble, ni les supports physiques comme les DVD."},
  {"question_code": "16.06.70", "question": "Cite un appareil de ta maison ou de ton appartement que l'on peut commander à distance par Wi-Fi ou avec une application.", "note": "Compte les appareils du foyer qui se pilotent par Wi-Fi ou via une application ; ne comptent pas les ordinateurs, smartphones et tablettes eux-mêmes, ni les appareils qui ne se commandent qu'avec une télécommande infrarouge classique."},
  {"question_code": "17.01.115", "question": "Cite un aliment ou une boisson que l'on peut acheter sur un marché de Noël en France, à Monaco ou en Suisse romande.", "note": "Compte uniquement ce qui se vend à manger ou à boire sur les marchés de Noël en France, à Monaco ou en Suisse romande, produits régionaux compris ; ne comptent pas les décorations, les cadeaux ni les plats servis seulement au restaurant."},
  {"question_code": "17.01.71", "question": "Cite une figure ou un symbole lié à l'Avent ou à la Saint-Nicolas en France, à Monaco ou en Suisse romande.", "note": "Compte les personnages, objets ou décors liés à l'Avent, à la Saint-Nicolas ou à la période de Noël ; les fêtes elles-mêmes et les lieux ne comptent pas."},
  {"question_code": "17.02.115", "question": "Cite une ville de France, de Monaco ou de Suisse romande connue pour son carnaval ou sa fête de carnaval.", "note": "Seule une ville dont le carnaval est réellement connu dans la région compte ; les villes d'autres pays comme Bâle ou Cologne ne comptent pas."}
]
```
