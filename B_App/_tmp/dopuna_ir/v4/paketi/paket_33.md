# Package 33 – long answer lists for a quiz game (Central Europe)

You are helping with a daily word quiz played in **Poland, Czechia, Slovakia and Hungary**. Each question asks the player to **name one thing**
(e.g. "Wymień warzywo"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Polish**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (Poland, Czechia, Slovakia and Hungary) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional Polish word for the same thing** (e.g. ziemniak / kartofel / pyra), common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Polish** (standard spelling with ą, ę, ł, ó, ś, ź, ż, ć, ń); everyday wording; names short (as a player would type them).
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
    ["Bakłażan", "Oberżyna"],
    ["Cukinia"],
    ["Ziemniak", "Kartofel", "Pyra"]
  ]
}
```

## Questions

```json
[
  {"question_code": "22.06.71", "question": "Wymień pojęcie z lekcji matematyki w szkole.", "note": "Liczy się termin matematyczny, który uczniowie szkół podstawowych lub średnich w Polsce, Czechach, na Słowacji lub na Węgrzech poznają na lekcjach; nie liczą się pojedyncze liczby, nazwy przedmiotów ani nazwiska matematyków (tylko nazwa twierdzenia lub pojęcia)."},
  {"question_code": "23.01.160", "question": "Wymień polityka, który był szefem państwa (prezydentem, regentem, naczelnikiem państwa) lub szefem rządu (premierem) jednego z krajów Grupy Wyszehradzkiej.", "note": "Liczy się osoba, która kiedykolwiek była szefem państwa lub premierem Polski, Czech, Słowacji lub Węgier (także w czasach Czechosłowacji); nie liczą się ministrowie, marszałkowie, przewodniczący partii ani inni politycy bez funkcji szefa państwa lub premiera."},
  {"question_code": "23.02.70", "question": "Wymień epokę, styl lub nurt w sztuce, architekturze albo literaturze.", "note": "Liczy się nazwa epoki, stylu lub ruchu z historii sztuki, architektury lub literatury; nie liczą się pojedynczy artyści, konkretne dzieła ani ogólne pojęcia typu „sztuka” czy „literatura”."},
  {"question_code": "23.03.160", "question": "Wymień ministerstwo, które istnieje w rządzie Polski, Czech, Słowacji lub Węgier.", "note": "Tylko resorty rządów tych czterech krajów; ten sam typ resortu w kilku krajach liczy się raz."},
  {"question_code": "23.04.160", "question": "Wymień władcę (króla, cesarza, księcia lub wielkiego księcia), który rządził na obszarze dzisiejszej Polski, Czech, Słowacji lub Węgier.", "note": "Liczy się władca (król, cesarz, książę, wielki książę, królowa lub księżna), który rządził na terenie dzisiejszej Polski, Czech, Słowacji lub Węgier, również jako władca części tych ziem; nie liczą się papieże, żony bez władzy ani władcy bez związku z tym regionem."}
]
```
