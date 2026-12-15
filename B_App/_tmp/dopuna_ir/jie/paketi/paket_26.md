# Package 26 – long answer lists for a quiz game (South-East Europe)

You are helping with a daily word quiz played in **Romania, Moldova, Bulgaria, Greece and Albania**. Each question asks the player to **name one thing**
(e.g. "Numește o legumă"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Romanian**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (Romania, Moldova, Bulgaria, Greece and Albania) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional or Moldovan word for the same thing** (e.g. roșie / pătlăgea roșie), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Romanian** (standard spelling with ă, â, î, ș, ț); everyday wording; names short (as a player would type them).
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
    ["Vânătă"],
    ["Dovlecel"],
    ["Roșie", "Pătlăgea roșie"]
  ]
}
```

## Questions

```json
[
  {"question_code": "18.02.190", "question": "Numește un club de fotbal din România, Moldova, Bulgaria, Grecia sau Albania care joacă sau a jucat în a doua sau a treia ligă a țării sale.", "note": "Clubul trebuie să fie din una dintre cele cinci țări ale regiunii și să fi jucat în a doua sau a treia divizie a țării sale. Nu se acceptă cluburi din alte țări, nici cluburi care au jucat doar în prima ligă."},
  {"question_code": "18.03.190", "question": "Numește un stadion de fotbal din România, Moldova, Bulgaria, Grecia sau Albania care poartă numele unei firme sau al unei mărci.", "note": "Stadionul trebuie să fie din una dintre cele cinci țări ale regiunii și numele lui trebuie să provină de la o firmă sau o marcă. Nu se acceptă stadioane denumite după persoane, orașe sau cluburi fără legătură cu o firmă."},
  {"question_code": "18.04.190", "question": "Numește un fotbalist care a jucat cel puțin un meci la o finală a Cupei Mondiale pentru România, Bulgaria sau Grecia.", "note": "Valabil doar pentru jucători care au jucat cel puțin un meci la o finală a Cupei Mondiale pentru România, Bulgaria sau Grecia; Moldova și Albania nu s-au calificat niciodată, iar meciurile de calificare, de club și de la Euro nu contează."},
  {"question_code": "19.01.70", "question": "Numește un sport olimpic de vară în care se joacă cu mingea.", "note": "Valabil pentru orice sport de vară din programul olimpic în care se folosește o minge (inclusiv mingea mică sau pucul de tenis, dar nu fluturașul de badminton); sporturile de iarnă și sporturile fără minge nu contează."},
  {"question_code": "19.02.190", "question": "Numește un sport de iarnă la care ai schiurile în picioare.", "note": "Valabil pentru sporturile de iarnă în care sportivul are schiuri în picioare; snowboardul, patinajul și sania nu contează."}
]
```
