# Package 30 – long answer lists for a quiz game (Turkey and Turkish diaspora)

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
  {"question_code": "21.05.71", "question": "Yemeklere tat ve koku vermek için kullanılan bir mutfak otunun adını söyle.", "note": "Taze ya da kurutulmuş yemek otunun adı sayılır; baharat tohumları (kimyon, karabiber gibi) ve sebze adları (ıspanak, lahana gibi) sayılmaz."},
  {"question_code": "21.06.70", "question": "Bir ağaçta ya da çalıda yetişen bir kabuklu yemişin adını söyle.", "note": "Ağaçta ya da çalıda yetişen kabuklu yemişin adı sayılır; toprak altında olgunlaşan yer fıstığı ve kurutulmuş meyveler (kuru üzüm, kuru erik gibi) sayılmaz."},
  {"question_code": "22.01.70", "question": "İnsan vücudunda bulunan bir kimyasal elementin adını söyle.", "note": "Kimyasal element adı sayılır (Türkçe ad ya da sembol); su, tuz, şeker gibi bileşikler ve kemik, kan gibi vücut parçaları sayılmaz."},
  {"question_code": "22.01.71", "question": "Madeni para veya takı yapımında kullanılan bir kimyasal element adını söyle.", "note": "Yalnızca tek bir kimyasal elementin adı sayılır; bronz, pirinç ve altın ayarı gibi alaşımlar ile element olmayan malzemeler kabul edilmez."},
  {"question_code": "22.02.70", "question": "Dünya dışına gerçekten gönderilmiş bir uzay aracı, uzay sondası veya uzay istasyonunun adını söyle.", "note": "Gerçekten fırlatılmış bir uzay aracı, sonda veya istasyon sayılır; planlanan ama fırlatılmamış projeler, uydu sınıfları ve gökcisimleri kabul edilmez."}
]
```
