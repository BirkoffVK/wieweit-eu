# Package 18 – long answer lists for a quiz game (German-speaking region)

You are helping with a daily word quiz played in **Germany, Austria, Switzerland and Liechtenstein**. Each question asks the player to **name one thing**
(e.g. "Nenne ein Gemüse"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in Germany, Austria, Switzerland or Liechtenstein might know and type.

The questions are in **German**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any part of Germany, Austria, Switzerland or Liechtenstein
   (regional dishes, local brands, dialect words, regional customs, local sports…) – as long as they fit the question.
   Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **Austrian or Swiss word for the same thing** (e.g. Tomate / Paradeiser, Fahrrad / Velo), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in German** (standard spelling with ä, ö, ü, ß); everyday wording; names short (as a player would type them).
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
    ["Karotte", "Möhre", "Rüebli"],
    ["Aubergine", "Melanzani"],
    ["Kohlrabi"]
  ]
}
```

## Questions

```json
[
  {"question_code": "12.05.70", "question": "Nenne ein Schmuckstück, das man um den Hals trägt.", "note": "Zählt: alles, was als Schmuck am Hals getragen wird. Nicht: Ohrringe, Armbänder, Schals, Krawatten."},
  {"question_code": "12.05.71", "question": "Nenne eine Tasche, die man vor allem in der Hand trägt.", "note": "Zählt: Taschen, die man überwiegend mit der Hand oder am Arm trägt. Nicht: Rucksäcke, Gürteltaschen, Geldbörsen."},
  {"question_code": "12.06.70", "question": "Nenne eine Kopfbedeckung, die Menschen im DACH-Raum im Alltag oder in der Freizeit tragen.", "note": "Mützen, Hüte, Kappen und Tücher zählen; Schutzhelme, Kronen und religiöse Kopfbedeckungen zählen nicht."},
  {"question_code": "13.01.70", "question": "Nenne eine Stadt in Deutschland, Österreich oder der Schweiz, in der ein Tatort-Ermittlerteam arbeitet oder früher gearbeitet hat.", "note": "Nur Städte in DE, AT oder CH zählen. Gefragt ist die Stadt, in der das Team ermittelt, nicht nur eine Stadt, die in einer einzelnen Folge vorkommt."},
  {"question_code": "13.01.71", "question": "Nenne eine Krimi-Autorin oder einen Krimi-Autor, der aus Deutschland, Österreich, der Schweiz oder Liechtenstein stammt oder dort lebt.", "note": "Gefragt sind Autoren von Kriminalromanen oder Krimi-Büchern. Drehbuchschreiber für Fernsehkrimis zählen nicht."}
]
```
