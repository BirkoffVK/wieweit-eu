# Package 22 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "15.05.71", "question": "Navedi igru koja se u odmoru igra na školskom dvorištu.", "note": "Vrijede dječje igre koje se u Ex-Yu regiji igraju na školskom dvorištu tijekom odmora, uz opremu ili bez nje, uključujući sportove poput nogometa. Ne vrijede igre na mobitelu ili računalu, igre koje se igraju samo na satu tjelesnog odgoja i nazivi bez igre (npr. „odmor“, „zvono“)."},
  {"question_code": "15.06.71", "question": "Navedi dječju pjesmicu koja se pjevala u vrtiću ili u osnovnoj školi od 70-ih do 2000-ih, u najmanje dvjema zemljama regije.", "note": "Vrijede dječje pjesme koje su se u razdoblju od 70-ih do 2000-ih pjevale u vrtićima ili prvim razredima osnovne škole u najmanje dvije zemlje regije, na bilo kojem jeziku regije. Ne vrijede pjesme koje su se pjevale samo u jednoj zemlji regije, pjesme naučene tek nakon 2000-ih ili samo kod kuće, niti pjesme koje su se pjevale isključivo na njemačkom ili u drugim zemljama izvan regije."},
  {"question_code": "15.06.85", "question": "Navedi slatkiš iz djetinjstva (70-e do 2000-e) koji se prodavao na prostoru bivše Jugoslavije.", "note": "Vrijede slatkiši koji su se u razdoblju od 70-ih do 2000-ih prodavali u najmanje dvije zemlje regije Ex-Yu, uključujući nasljednike iste marke. Ne vrijede slatkiši koji su se prodavali samo u jednoj zemlji regije ili nakon 2000-ih, niti sladoled, žvakaće gume i žitarice ako nisu slatkiši."},
  {"question_code": "16.02.70", "question": "Navedi aplikaciju ili platformu na kojoj se objavljuju fotografije ili videozapisi.", "note": "Vrijede aplikacije i platforme čija je glavna svrha dijeljenje fotografija ili videa, javno ili privatno. Ne vrijede obične aplikacije za dopisivanje (WhatsApp, Viber), preglednici, pretraživači ni pojmovi poput „kamera“ ili „galerija“ koji označavaju funkciju, a ne platformu."},
  {"question_code": "16.02.71", "question": "Navedi uslugu ili aplikaciju kojom se mogu voditi videopozivi.", "note": "Vrijede nazivi aplikacija i usluga za videopozive; ne vrijede opći pojmovi (npr. „videopoziv“, „kamera“) ni nazivi uređaja."}
]
```
