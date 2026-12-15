# Package 27 – long answer lists for a quiz game (South-East Europe)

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
  {"question_code": "19.02.70", "question": "Numește un sport de iarnă care se practică pe gheață.", "note": "Valabil pentru sporturile de iarnă olimpice sau consacrate care au loc pe gheață sau pe pistă înghețată; sporturile pe zăpadă, precum schiul, nu contează."},
  {"question_code": "19.03.70", "question": "Numește un aparat sau echipament de antrenament folosit la sală sau acasă.", "note": "Se acceptă doar un aparat sau echipament concret de antrenament, nu exerciții, sporturi sau locuri precum sala de fitness."},
  {"question_code": "19.05.70", "question": "Numește un sport cu minge în care mingea se lovește cu o rachetă, o bâtă, o crosă sau alt băț.", "note": "Se acceptă doar sporturi cu minge jucate cu un băț sau o rachetă; nu contează fotbalul, handbalul, baschetul, polo pe apă și hocheiul pe gheață (cu pucă)."},
  {"question_code": "19.06.190", "question": "Numește o cursă de raliu, ciclism sau motociclism care are loc sau a avut loc în Grecia, România, Bulgaria, Moldova sau Albania.", "note": "Doar competiții de raliu, ciclism pe șosea sau motociclism din aceste țări; fără sporturi de echipă și fără curse de tenis."},
  {"question_code": "20.01.70", "question": "Numește un animal sălbatic din regiune care este activ mai ales noaptea.", "note": "Se acceptă doar animale sălbatice care sunt active în principal noaptea sau la amurg; nu contează animalele domestice și nu animalele active ziua, precum căprioara sau veverița."}
]
```
