# Package 33 – long answer lists for a quiz game (German-speaking region)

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
  {"question_code": "22.01.71", "question": "Nenne ein chemisches Element, aus dem Münzen oder Schmuck hergestellt werden.", "note": "Nur reine Elemente, keine Legierungen wie Bronze, Messing oder Stahl."},
  {"question_code": "22.02.70", "question": "Nenne ein Raumfahrzeug, eine Raumsonde oder eine Raumstation, die tatsächlich ins All gebracht wurde.", "note": "Zählt, was wirklich gestartet ist, auch Satelliten und Teleskope. Keine Pläne, keine Science-Fiction-Raumschiffe, keine Raketen ohne Nutzlast."},
  {"question_code": "22.02.71", "question": "Nenne ein Sternbild, das man von Mitteleuropa aus am Nachthimmel sehen kann.", "note": "Zählt jedes benannte Sternbild, auch Sternzeichen. Sternbilder nur der Südhalbkugel zählen nicht. Asterismen wie der Große Wagen gelten nur als Alias."},
  {"question_code": "22.03.70", "question": "Nenne eine Einheit der Physik, deren Name auf eine Person zurückgeht.", "note": "Gilt für Einheiten aus der Physik (z. B. Kraft, Energie, Strom, Temperatur, Strahlung), deren Name nach einer Person benannt ist; Vorsilben wie Kilo oder Mega zählen nicht, Einheiten mit einem allgemeinen Namen wie Meter oder Sekunde nicht."},
  {"question_code": "22.03.71", "question": "Nenne eine alte Maßeinheit für Länge, Gewicht oder Menge, die früher in mindestens zwei DACH-Ländern üblich war.", "note": "Historische Längen-, Gewichts- oder Hohlmaße, keine heute gesetzlich gültigen SI-Einheiten wie Meter oder Kilogramm; die Einheit muss in mindestens zwei der vier Länder gegolten haben."}
]
```
