# Package 25 – long answer lists for a quiz game (Turkey and Turkish diaspora)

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
  {"question_code": "17.06.70", "question": "Sonbaharda Türkiye'de ve Türk topluluklarında genellikle sofraya gelen bir yiyecek, meyve veya içecek söyle.", "note": "Sayılır: sonbaharda (Eylül–Kasım) hasat zamanı olan veya mevsimine göre sofraya tipik olarak gelen somut yiyecek, meyve ve içecekler; sadece genel kategoriler (ör. çorba, tatlı) ve mevsimi belirgin olmayan ürünler sayılmaz."},
  {"question_code": "18.02.235", "question": "Türkiye veya Almanya, Avusturya, Hollanda, Fransa ya da Belçika'dan, kendi ülkesinin ikinci veya üçüncü liginde oynamış ya da oynayan bir futbol kulübü söyle.", "note": "Sayılır: bu ülkelerden, kendi ülkesinin ikinci veya üçüncü liginde (TFF 1. Lig, TFF 2. Lig, 2. Bundesliga, 3. Liga, Ligue 2, Eerste Divisie vb.) oynamış veya oynayan kulüpler, eski ve güncel adlarıyla; sadece birinci ligde oynamış kulüpler, milli takımlar ve oyuncular sayılmaz."},
  {"question_code": "18.03.235", "question": "Türkiye veya Almanya, Avusturya, Hollanda, Fransa ya da Belçika'da adını bir şirketten veya markadan alan bir futbol stadyumunu söyle.", "note": "Sayılır: adında şirket, marka veya sponsor adı bulunan stadyumlar (güncel veya eski adları); şehir, kişi, tarih veya semt adını taşıyan stadyumlar sayılmaz."},
  {"question_code": "18.04.235", "question": "Dünya Kupası finallerinde Türkiye, Almanya, Hollanda, Fransa, Avusturya veya Belçika milli takımında en az bir maç oynamış bir futbolcuyu söyle.", "note": "Sadece Dünya Kupası final turnuvasında en az bir resmi maçta forma giymiş futbolcular sayılır; eleme maçları, hazırlık maçları ve kulüp takımları sayılmaz."},
  {"question_code": "19.01.70", "question": "Yaz Olimpiyatlarında top kullanılan bir sporu söyle.", "note": "Sadece Olimpiyat Oyunlarının yaz programında yer alan ve topla oynanan sporlar sayılır; kış sporları ve topsuz sporlar sayılmaz."}
]
```
