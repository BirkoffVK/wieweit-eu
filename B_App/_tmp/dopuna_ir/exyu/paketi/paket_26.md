# Package 26 – long answer lists for a quiz game (former Yugoslavia region)

You are helping with a daily word quiz played in **Croatia, Serbia, Bosnia and Herzegovina, Slovenia, Montenegro, North Macedonia and Kosovo**.
Each question asks the player to **name one thing** (e.g. "Navedi neko povrće"). The player types one answer. Every correct answer counts,
and **the rarer a correct answer, the more it scores**. So the game needs, for each question, the **longest possible list of correct answers** –
not only the obvious ones, but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Croatian**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of the seven countries (regional dishes, local brands,
   local customs, music, sport, nature…) – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **Serbian or Bosnian word or form for the same thing** (e.g. rajčica / paradajz, mrkva / šargarepa,
   ekavian forms like mleko / mlijeko), common abbreviation. Latin script only, no Cyrillic. No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Croatian** (Latin script with č, ć, š, ž, đ); everyday wording; names short (as a player would type them).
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
    ["Mrkva", "Šargarepa"],
    ["Rajčica", "Paradajz"],
    ["Patlidžan"]
  ]
}
```

## Questions

```json
[
  {"question_code": "18.04.85", "question": "Navedi nogometaša koji je na Svjetskom prvenstvu igrao za Jugoslaviju ili za neku od zemalja nastalih nakon nje.", "note": "Vrijede igrači koji su barem jednom nastupili na završnici SP-a za Jugoslaviju (1930.–1990.), Hrvatsku (1998.+), Sloveniju (2002., 2010.), BiH (2014.) ili Srbiju i Crnu Goru (2006.), a ne vrijede kvalifikacije, treneri ni igrači za druge reprezentacije."},
  {"question_code": "19.01.70", "question": "Navedi olimpijski ljetni sport u kojem se igra loptom.", "note": "Vrijede olimpijski sportovi Ljetnih igara u kojima se igra loptom (uključujući 3x3 i plažne varijante), a ne vrijede zimski sportovi, badminton (volan) i sportovi bez lopte."},
  {"question_code": "19.02.70", "question": "Navedi zimski sport koji se odvija na ledu.", "note": "Vrijede zimski sportovi koji se odvijaju na ledenoj površini ili na umjetnoj ledenoj stazi (bob, skeleton, sanjkanje), a ne vrijede sportovi na snijegu bez leda (skijanje, biatlon, snowboard)."},
  {"question_code": "19.02.85", "question": "Navedi zimski sport u kojem imaš skije na nogama.", "note": "Vrijede zimski sportovi u kojima se na nogama nose skije (alpsko, nordijsko, freestyle, telemark, turno skijanje), a ne vrijede snowboard, sanjkanje, klizanje i skijanje na vodi."},
  {"question_code": "19.03.70", "question": "Navedi trenažnu spravu na kojoj se vježba u teretani ili kod kuće.", "note": "Vrijedi svaka sprava ili pomagalo za trening, od velikih strojeva do utega i traka. Ne vrijede pojedinačne vježbe bez sprave (sklekovi, trbušnjaci), odjeća ni dodaci poput remena i rukavica."}
]
```
