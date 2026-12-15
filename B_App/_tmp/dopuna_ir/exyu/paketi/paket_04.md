# Package 04 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "04.01.71", "question": "Navedi jezero okruženo visokim planinama.", "note": "Vrijede jezera u regiji koja su jasno okružena visokim planinama (npr. Durmitor, Julijske Alpe, Galičica, Šar planina) i umjetna jezera u takvom planinskom okruženju. Ne vrijede jezera u nizini, krška jezera bez planina oko sebe (npr. Plitvička jezera), jezera okružena samo brdima i jezera izvan regije (npr. Bodensee, Königssee, Gardsko jezero)."},
  {"question_code": "04.03.85", "question": "Navedi otok u Jadranskom moru koji se ne može doći mostom ni nasipom.", "note": "Vrijede otoci u Jadranu koji nisu spojeni s kopnom mostom ili nasipom, pa se do njih dolazi samo brodom, trajektom ili avionom. Ne vrijede otoci spojeni mostom ili nasipom s kopnom (npr. Krk, Čiovo, Pag, Murter, Vir), poluotoci i Sveti Stefan (spojen nasipom), te otoci izvan Jadrana (npr. u Sjevernom ili Baltičkom moru)."},
  {"question_code": "04.04.85", "question": "Navedi planinu ili planinski lanac na prostoru bivše Jugoslavije.", "note": "Vrijede sve planine i planinski lanci na području regije (Hrvatska, Slovenija, BiH, Srbija, Crna Gora, Sjeverna Makedonija, Kosovo), uključujući one koje se pružaju preko granice. Ne vrijede planine izvan regije (npr. Alpe izvan Slovenije, Karpati, Rodope, Pirin) ni pojedinačni vrhovi bez imena planine ili planinskog lanca."},
  {"question_code": "04.04.86", "question": "Navedi drvo koje raste u šumama na prostoru bivše Jugoslavije.", "note": "Vrijede drvenaste vrste koje prirodno rastu ili su se udomaćile u šumama bilo gdje u regiji (ravnica, Dinaridi, Alpe, Balkan). Ne vrijede ukrasne vrste koje rastu samo u parkovima, voćnjacima i gradskim nasadima, vrste koje rastu samo izvan regije i grmlje koje nije drvo."},
  {"question_code": "04.05.70", "question": "Navedi divlju životinju koja živi u nekom nacionalnom parku u regiji.", "note": "Vrijede divlje životinje koje slobodno žive u nekom nacionalnom parku u regiji (HR, SI, BiH, RS, ME, MK, Kosovo). Ne vrijede domaće životinje, životinje iz zoološkog vrta ni životinje iz uzgoja ili kaveza."}
]
```
