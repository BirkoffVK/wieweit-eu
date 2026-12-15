# Package 04 – long answer lists for a quiz game (France and Monaco)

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
  {"question_code": "03.06.115", "question": "Cite une ville de la région qui possède un port.", "note": "Une ville de la région dotée d'un port maritime, fluvial ou lacustre ; un village sans port ou une simple plage ne compte pas."},
  {"question_code": "03.06.116", "question": "Cite un pont qui traverse le Rhône.", "note": "Un pont qui enjambe le Rhône en France ou en Suisse (Genève, Valais, Lyon, Avignon, Arles...) ; les ponts sur d'autres fleuves ou sur le Rhin ne comptent pas."},
  {"question_code": "04.01.70", "question": "Cite un lac de la région où l'on peut bien se baigner en été.", "note": "Un lac naturel ou artificiel de France, Corse ou Suisse romande, où la baignade l'été est pratiquée ; la mer, les étangs non baignables et les piscines ne comptent pas."},
  {"question_code": "04.01.71", "question": "Cite un lac entouré de hautes montagnes.", "note": "Comptent les lacs naturels ou de barrage de France (Corse comprise) ou de Suisse romande dont les rives sont bordées de hautes montagnes ; les lacs de plaine ou de collines ne comptent pas."},
  {"question_code": "04.03.115", "question": "Cite une île de France ou de Suisse romande que l'on ne peut pas rejoindre par un pont ou une digue.", "note": "Comptent les îles de France (Corse comprise) qui ne sont reliées au continent ni par un pont ni par une digue, donc accessibles seulement en bateau ou en avion ; les îles reliées par pont ou digue (île de Ré, île d'Oléron, Noirmoutier) ne comptent pas."}
]
```
