# Package 25 – long answer lists for a quiz game (British Isles)

You are helping with a daily word quiz played in **the United Kingdom (England, Scotland, Wales, Northern Ireland) and Ireland**. Each question asks the player to **name one thing**
(e.g. "Name a vegetable"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **English**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (the United Kingdom (England, Scotland, Wales, Northern Ireland) and Ireland) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **Scottish, Irish or Welsh English word or spelling variant for the same thing** (e.g. swede / turnip / neep), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in English** (British spelling); everyday wording; names short (as a player would type them).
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
    ["Aubergine", "Eggplant"],
    ["Courgette", "Zucchini"],
    ["Swede", "Neep"]
  ]
}
```

## Questions

```json
[
  {"question_code": "16.06.70", "question": "Name a device in your home that you can control remotely over Wi-Fi or through an app.", "note": "The answer must be a device or appliance in a house or flat that can be operated over Wi-Fi or through a smartphone app. Devices only operated by an infrared remote, a wired switch or a Bluetooth connection in the same room do not count. General types of device count."},
  {"question_code": "17.01.100", "question": "Name a food or drink that you can buy at a Christmas market in Britain or Ireland.", "note": "Only foods and drinks sold at Christmas markets or festive stalls in Great Britain, Northern Ireland or the Republic of Ireland count. Restaurant dishes that are not usually sold at market stalls, and events or stall names, do not count."},
  {"question_code": "17.01.71", "question": "Name a figure or symbol from the Advent or Christmas season that is typical in Britain or Ireland.", "note": "Only figures and symbols linked to Advent or Christmas that are common in Britain or Ireland count; foods, songs, films and places do not."},
  {"question_code": "17.02.100", "question": "Name a town or city in Britain or Ireland known for its carnival, festival of masks or costume parade.", "note": "Give the town or city where the carnival, masked festival or costume parade takes place; a country, a region or a festival name alone does not count."},
  {"question_code": "17.04.100", "question": "Name a public holiday that is observed in at least two of the countries of Britain and Ireland (England, Scotland, Wales, Northern Ireland, Republic of Ireland).", "note": "The holiday must be an official public or bank holiday in at least two of these countries; a holiday in only one country (e.g. St Andrew's Day in Scotland) or a day that is not a holiday (e.g. St George's Day) does not count."}
]
```
