# Package 21 – long answer lists for a quiz game (South-East Europe)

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
  {"question_code": "14.05.190", "question": "Numește un compozitor de muzică clasică născut în această regiune (România, Moldova, Bulgaria, Grecia sau Albania).", "note": "Contează locul nașterii în una dintre cele cinci țări, nu cetățenia; compozitorii născuți în alte țări nu se acceptă, iar compozitorii de muzică ușoară sau de film nu se acceptă."},
  {"question_code": "14.06.70", "question": "Numește o legendă internațională a muzicii, cunoscută doar sub un singur nume.", "note": "Se acceptă doar artiști cunoscuți internațional sub un singur nume (mononime sau nume de scenă, ex. Madonna, Adele); nu se acceptă nume complete cu prenume și nume de familie."},
  {"question_code": "15.01.70", "question": "Numește o materie școlară predată în școlile de cultură generală.", "note": "Se acceptă materii obligatorii sau opționale predate în școala generală sau în liceu din țările regiunii; nu se acceptă ore de dirigenție, pauze, clase, activități extrașcolare sau denumiri de școli."},
  {"question_code": "15.01.71", "question": "Numește un obiect pe care elevii îl folosesc sau îl aduc la ore.", "note": "Se acceptă obiecte pe care elevii le folosesc sau le aduc în timpul orelor (ex. creion, caiet); nu se acceptă mobilier, clădiri, tablă sau persoane."},
  {"question_code": "15.03.70", "question": "Numește un joc de cărți în care se câștigă mâini.", "note": "Se acceptă orice joc de cărți în care se câștigă mâini (stihuri), inclusiv jocurile cu licitație; nu se acceptă jocuri fără mâini, precum poker, remi sau rummy."}
]
```
