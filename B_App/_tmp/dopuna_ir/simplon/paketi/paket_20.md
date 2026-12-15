# Package 20 – long answer lists for a quiz game (Turkey and Turkish diaspora)

You are helping with a daily word quiz played in **Turkey and among Turkish speakers in Germany, Austria, Switzerland, France, the Netherlands and Belgium**. Each question asks the player to **name one thing**
(e.g. "Bir sebze söyle"). The player types one answer. Every correct answer counts, and **the rarer a correct answer, the more it scores**.
So the game needs, for each question, the **longest possible list of correct answers** – not only the obvious ones,
but above all the long tail: less common, regional, specialist and surprising answers that are still correct
and that some players somewhere in the region might know and type.

The questions are in **Turkish**. Below are 5 questions (JSON). `note` (if present) is a hint shown to the player under the question – it limits what counts.

## Your task

For each question, list **every correct answer you can find**:

1. **No upper limit.** Do not stop at 50, 100 or 200. Open questions should usually get several hundred answers –
   keep going as long as you can still find correct ones. A short list is a failed answer.
   Closed questions get the full list, nothing more.
2. **Order:** well-known answers first, then the long tail.
3. **Think across the whole region:** include things known in any of these countries (Turkey and among Turkish speakers in Germany, Austria, Switzerland, France, the Netherlands and Belgium) – regional dishes, local brands,
   local customs, music, sport, nature… – as long as they fit the question. Things from other countries also count if people in the region know them.
4. **One answer = one thing.** Different names or spellings of the same thing are aliases of one answer, not separate answers.
   Aliases: short name, full name, **regional Turkish word for the same thing**, common abbreviation.
   No translations into other languages. Max. 5 aliases.

## Rules

- **Answers in Turkish** (standard spelling with ç, ğ, ı, İ, ö, ş, ü); everyday wording; names short (as a player would type them).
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
    ["Patlıcan"],
    ["Kabak"],
    ["Biber"]
  ]
}
```

## Questions

```json
[
  {"question_code": "14.02.71", "question": "Telleri parmakla ya da tızrapla çekerek çalınan bir enstrüman söyle.", "note": "Enstrüman tellerinin çekilerek (koparılarak) çalındığı çalgı olmalı; keman gibi yayla çalınanlar, piyano gibi tuşlu ya da üflemeli çalgılar sayılmaz."},
  {"question_code": "14.03.71", "question": "Türkiye'de ve Türk topluluklarının yaşadığı ülkelerde 1970'li yıllarda ortaya çıkan ya da bu yıllarda büyük çıkış yapan bir müzik türünü söyle.", "note": "Sadece müzik türü (tarz) sayılır; tek bir sanatçı, grup, şarkı veya albüm kabul edilmez. Tür 1970'lerde doğmuş olmalı ya da bu on yılda ilk kez büyük ilgi görmüş olmalı."},
  {"question_code": "14.04.235", "question": "Türkiye'de ya da Almanya, Fransa, Hollanda, Avusturya ve Belçika'da açık havada düzenlenen bir müzik festivalini söyle.", "note": "Müzik festivali olmalı ve ağırlıklı olarak açık havada yapılmalı (park, açık hava sahnesi, havaalanı, sokak); yalnızca kapalı salonda yapılan etkinlikler, tek konserler ve müzik dışı festivaller kabul edilmez."},
  {"question_code": "14.04.236", "question": "Türkiye'de ya da Almanya, Fransa, Hollanda, Avusturya ve Belçika'da konser verilen belirli bir mekanı söyle (salon, stadyum, konser salonu ya da açık hava sahnesi).", "note": "Adı belli bir konser mekanı sayılır; sadece şehir adı, genel bir terim (ör. \"stadyum\") veya tek bir konser kabul edilmez."},
  {"question_code": "14.05.235", "question": "Türkiye'de doğmuş bir klasik müzik bestecisini söyle.", "note": "Doğum yeri Türkiye sınırları içinde olan bir klasik (ozbiljne) besteci; yalnızca yorumcu olan sanatçılar, halk müziği bestecileri ve Türkiye dışında doğmuş besteciler kabul edilmez."}
]
```
