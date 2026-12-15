# Package 03 – long answer lists for a quiz game (Turkey and Turkish diaspora)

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
  {"question_code": "03.05.235", "question": "İstanbul'da bir metro, tramvay, Marmaray veya füniküler durağının adını söyle.", "note": "Yalnızca İstanbul'daki metro, tramvay, Marmaray veya füniküler durakları sayılır; otobüs durakları ve vapur iskeleleri sayılmaz."},
  {"question_code": "03.05.71", "question": "Toplu taşımada binmek için geçerli bir bilet ya da abonman adını söyle.", "note": "Sadece Türkiye, Almanya, Fransa, Hollanda, Avusturya ve Belçika'da şehir içi veya bölgesel toplu taşımada (otobüs, tramvay, metro, vapur, tren) kullanılan bilet, kart ya da abonman sayılır; uçak, otel veya başka sektörlere ait biletler ve sadece genel \"bilet\" kelimesi kabul edilmez."},
  {"question_code": "03.06.235", "question": "Türkiye'de ya da Almanya, Fransa, Hollanda, Avusturya veya Belçika'da limanı olan bir şehrin adını söyle.", "note": "Deniz, nehir veya kanal limanı olan gerçek bir şehir sayılır; sadece küçük marina, köy veya liman olmayan şehirler kabul edilmez."},
  {"question_code": "03.06.236", "question": "Türkiye'de ya da Almanya, Fransa, Hollanda, Avusturya veya Belçika'da büyük bir nehrin ya da boğazın üzerinden geçen bir köprünün adını söyle.", "note": "Sadece bu ülkelerde bir nehir, boğaz, kanal veya vadi üzerinden geçen köprü ya da viyadük sayılır; sadece şehir adı, başka ülkedeki köprü veya genel \"köprü\" kelimesi kabul edilmez."},
  {"question_code": "04.01.70", "question": "Türkiye'de ya da Almanya, Fransa, Hollanda, Avusturya veya Belçika'da yazın içinde yüzmenin iyi olduğu bir göl adını söyle.", "note": "Sadece göller sayılır (deniz, nehir, havuz veya baraj kabul edilmez); yazın yüzmenin yaygın ve bilinen olduğu göller geçerlidir, yüzmesi yasak olan göller kabul edilmez."}
]
```
