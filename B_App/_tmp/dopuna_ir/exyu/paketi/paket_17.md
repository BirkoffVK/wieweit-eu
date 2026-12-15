# Package 17 – long answer lists for a quiz game (former Yugoslavia region)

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
  {"question_code": "12.06.85", "question": "Navedi pokrivalo za glavu koje ljudi nose u svakodnevici ili u slobodno vrijeme.", "note": "Vrijedi bilo koje pokrivalo za glavu koje ljudi u regiji nose svakodnevno ili u slobodno vrijeme. Ne vrijede kacige, maske, frizure, kapuljače ni šalovi koji se nose oko vrata. Ne vrijede isključivo ceremonijalna pokrivala (npr. biskupska mitra)."},
  {"question_code": "13.01.85", "question": "Navedi pisca, pjesnika ili književnicu s prostora bivše Jugoslavije.", "note": "Vrijede autori i autorice (pisci, pjesnici, književnici, književnice, dramatici) rođeni ili djelujući na prostoru bivše Jugoslavije, uključujući sedam zemalja regije. Ne vrijede autori koji su djelovali isključivo izvan tog prostora (npr. Ismail Kadare iz Albanije), prevoditelji, ilustratori ni novinari bez književnog rada."},
  {"question_code": "13.01.86", "question": "Navedi naziv krimi-serije ili filma s policajcem ili detektivom u glavnoj ulozi.", "note": "Samo naslovi serija i filmova, bez glumaca, likova i dokumentaraca."},
  {"question_code": "13.02.70", "question": "Navedi lik iz dječje knjige, dječje radio-drame ili dječje serije.", "note": "Vrijedi bilo koji lik (ljudski, životinjski, bajkoviti) iz dječje knjige, bajke, dječje crtane ili igrane serije, dječje radio-drame ili crtića, iz regije ili inozemstva. Ne vrijede stvarne osobe, glumci, autori ni likovi isključivo iz filmova i serija za odrasle."},
  {"question_code": "13.02.85", "question": "Navedi autora ili autoricu dječjih knjiga s prostora bivše Jugoslavije.", "note": "Vrijede autori i autorice dječjih knjiga (priče, slikovnice, dječja poezija) rođeni ili aktivni na prostoru regije (HR, SI, BiH, RS, CG, SM, Kosovo). Ne vrijede autori koji su pisali isključivo za odrasle, strani autori bez veze s regijom ni ilustratori bez vlastitog teksta."}
]
```
