# Package 12 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "09.04.70", "question": "Navedi jednu sortu jabuke.", "note": "Vrijede nazivi sorti jabuka koje se uzgajaju ili prodaju u regiji. Ne vrijede opći nazivi (jabuka, pita od jabuka), druge vrste voća i proizvodi od jabuka (sok, džem, pekmez)."},
  {"question_code": "09.04.71", "question": "Navedi jednu salatu koja se jede kao prilog ili kao samostalno jelo.", "note": "Vrijede nazivi salata koje se služe u regiji kao prilog ili samostalno jelo. Ne vrijede pojedinačno povrće, namazi (ajvar), kiseli kupus ni jela koja nisu salate."},
  {"question_code": "09.05.85", "question": "Navedi način pripreme kave ili vrstu kave koju možeš naručiti u kafiću na prostoru bivše Jugoslavije.", "note": "Vrijede načini pripreme i vrste kave koje se redovno nude u kafićima regije pod tim nazivom. Ne vrijede marke kave, sirovine (zrno, mljevena kava), čajevi i kakao te dodaci (šlag, sirup) bez vrste kave."},
  {"question_code": "09.05.86", "question": "Navedi pivo (marku piva) koje se proizvodi na prostoru bivše Jugoslavije.", "note": "Vrijede samo marke piva proizvedene u regiji (Hrvatska, Slovenija, BiH, Srbija, Crna Gora, Sjeverna Makedonija, Kosovo). Ne vrijede strane marke koje se samo uvoze, vrste piva (lager, pšenica, tamno) i pivovare bez marke."},
  {"question_code": "09.06.85", "question": "Navedi kolač ili slasticu koja se peče ili jede na prostoru bivše Jugoslavije.", "note": "Vrijede kolači, slastice i peciva (slatka ili slana) koja se peku ili jedu u regiji, domaća ili široko rasprostranjena. Ne vrijede opći pojmovi bez naziva (kolač, torta, slastica), čokoladni proizvodi ni jela koja nisu peciva."}
]
```
