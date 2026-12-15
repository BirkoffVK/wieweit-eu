# Package 32 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "22.02.71", "question": "Navedi zviježđe koje se s područja Ex-Yu može vidjeti na noćnom nebu.", "note": "Vrijede službena zviježđa koja se golim okom mogu vidjeti barem dio godine s područja regije (oko 40–46° sjeverne širine), pa i ona na južnom dijelu neba. Ne vrijede zvjezdana jata i asterizmi kao samostalni odgovori (Plejade, Velika kola, Sjeverni križ) – oni idu samo kao aliasi. Ne vrijede zviježđa koja s ovih širina nikad ne izlaze iznad horizonta (Južni križ, Kentaur)."},
  {"question_code": "22.03.70", "question": "Navedi mjernu jedinicu u fizici čiji naziv potječe od neke osobe.", "note": "Vrijede fizikalne mjerne jedinice (SI i izvan SI) nazvane po osobi, uključujući one koje u regiji nose poznata imena (tesla po Nikoli Tesli). Ne vrijede jedinice s nazivom koji nije osoba (metar, sekunda, kilogram), prefiksi (kilo-, mili-), fizikalne konstante, zakoni (Ohmov zakon) i uređaji (voltmetar)."},
  {"question_code": "22.03.85", "question": "Navedi staru mjernu jedinicu za duljinu, težinu, površinu ili količinu koja se nekad koristila na prostoru bivše Jugoslavije.", "note": "Vrijedi: stare, danas uglavnom neslužbene jedinice (prije metričkog sustava, uključujući osmanske, austrougarske i lokalne) za duljinu, masu, površinu ili količinu, koje su se koristile na prostoru bivše Jugoslavije. Ne vrijedi: današnje SI jedinice (metar, kilogram, litra, hektar, kubni metar) i aktualne zakonske jedinice; nazivi valuta; jedinice koje su se koristile samo u drugim regijama ili samo u njemačkom području."},
  {"question_code": "22.04.85", "question": "Navedi izumitelja ili znanstvenika s prostora bivše Jugoslavije.", "note": "Vrijedi: osoba rođena na području bivše Jugoslavije (danas Hrvatska, Slovenija, BiH, Srbija, Crna Gora, Sjeverna Makedonija, Kosovo) ili koja je ondje većinom djelovala, a poznata je po izumu, patentu, otkriću ili znanstvenom radu. Ne vrijedi: osobe koje su tu samo kratko boravile; tvrtke i izumi bez poznate osobe; osobe koje nemaju veze s regijom."},
  {"question_code": "22.06.71", "question": "Navedi pojam iz školske nastave matematike.", "note": "Vrijedi: matematički pojam, izraz ili oznaka koji se obrađuje u školskoj nastavi matematike (osnovna ili srednja škola) u bilo kojoj zemlji regije; prihvaćaju se i srpski, bosanski i crnogorski oblici istog pojma. Ne vrijedi: naziv predmeta (matematika), ime osobe, pojam iz drugih predmeta, pojam koji se obrađuje samo na fakultetu."}
]
```
