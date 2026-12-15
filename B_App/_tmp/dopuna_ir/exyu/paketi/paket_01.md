# Package 01 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "01.02.85", "question": "Navedi veći grad na prostoru bivše Jugoslavije kroz koji teče rijeka.", "note": "Vrijedi veći grad čijim gradskim područjem teče rijeka (uključujući rijeke koje prolaze kroz grad ili se u njemu spajaju). Ne vrijede manja mjesta, gradovi koji su samo blizu rijeke ili uz jezero, ni rijeke koje teku pored grada, a ne kroz njega."},
  {"question_code": "01.03.85", "question": "Navedi mjesto na prostoru bivše Jugoslavije u čijem su imenu „Toplice“, „Banja“ ili „Terme“.", "note": "Vrijedi naselje (grad, općina, selo) čije ime sadrži riječ „Toplice“, „Banja“ ili „Terme“ kao zasebnu riječ. Ne vrijede lječilišta, hoteli ni ustanove s tim nazivima bez naselja, niti imena u kojima te riječi postoje samo kao dio druge riječi (npr. Banjica)."},
  {"question_code": "01.04.85", "question": "Navedi vinorodnu regiju ili vinogorje na prostoru bivše Jugoslavije.", "note": "Vrijedi vinorodna regija, podregija ili vinogorje u nekoj od zemalja regije (uključujući i uže vinske krajeve s vlastitim nazivom). Ne vrijede pojedinačna vina, sorte grožđa (npr. Plavac, Žilavka), vinarije ni gradovi koji nemaju vlastitu vinogorsku oznaku."},
  {"question_code": "01.05.70", "question": "Navedi otok koji je popularno turističko odredište.", "note": "Vrijedi otok u regiji koji je poznata turistička destinacija: jadranski otoci u Hrvatskoj i Crnoj Gori, Blejski otok i Ada Bojana. Ne vrijede obalna naselja, poluotoci ni otočići bez turističke važnosti, a Srbija, BiH, Kosovo i Sjeverna Makedonija nemaju morske otoke koji bi se računali."},
  {"question_code": "01.05.71", "question": "Navedi lječilište s termalnim, slanim ili ljekovitim kupalištem.", "note": "Vrijedi naselje u regiji poznato po termalnom, mineralnom, slanom ili ljekovitom izvoru ili kupalištu (toplice, banja, terme, lječilište). Ne vrijede obalna kupališta bez ljekovitih izvora ni hoteli s bazenom bez prirodnog izvora."}
]
```
