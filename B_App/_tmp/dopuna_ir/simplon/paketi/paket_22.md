# Package 22 – long answer lists for a quiz game (Turkey and Turkish diaspora)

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
  {"question_code": "15.04.235", "question": "Türkiye'de ve diasporada çocukların eskiden sevdiği, ahşaptan yapılmış bir oyuncak adını söyle.", "note": "Sadece ahşaptan yapılmış oyuncakların adı sayılır; oyunlar, tahta olmayan oyuncaklar ve sadece \"tahta\" gibi malzeme adı kabul edilmez."},
  {"question_code": "15.04.236", "question": "Türkiye'de ve diasporada çocukların dışarıda, elektrik, pil veya motor olmadan oynadığı bir oyuncak adını söyle.", "note": "Sadece dışarıda oynanan ve elektrik, pil veya motor gerektirmeyen oyuncak nesnelerin adı sayılır; oyun kuralları, oyun alanları ve sadece fiil ya da genel kavramlar kabul edilmez."},
  {"question_code": "15.05.70", "question": "Okula götürülen ekmeğin üzerine genellikle konan bir malzeme adını söyle.", "note": "Sadece ekmeğin üzerine konan tek malzemelerin adı sayılır; hazır öğün ya da yemek tarifleri, ekmek ve sandviç kendisi kabul edilmez."},
  {"question_code": "15.05.71", "question": "Teneffütte okul bahçesinde oynanan bir oyunun adını söyle.", "note": "Sadece oyun adı sayılır, oyunun Türkiye'de veya bölgenin başka ülkelerindeki okullarda oynanması yeterlidir; bir spor dalı yalnızca okul bahçesinde oynanıyorsa kabul edilir, yalnızca bilgisayar veya telefon oyunları sayılmaz."},
  {"question_code": "15.06.235", "question": "Çocukken 70'lerden 2000'lere kadar yediğin ve bölgedeki en az iki ülkede (Türkiye, Almanya, Fransa, Hollanda, Avusturya, Belçika) satılan bir şekeri söyle.", "note": "Sadece bu dönemde çocuklukta yenen ve bölgenin en az iki ülkesinde satılmış şekerler sayılır; marka adı veya tanınan ürün adı yeterlidir, genel kategoriler (ör. \"çikolata\", \"şeker\") ve yalnızca tek ülkede satılan ürünler sayılmaz."}
]
```
