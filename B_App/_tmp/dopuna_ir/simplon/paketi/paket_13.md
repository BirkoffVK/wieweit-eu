# Package 13 – long answer lists for a quiz game (Turkey and Turkish diaspora)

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
  {"question_code": "09.04.71", "question": "Garnitür olarak ya da tek başına yenen bir salata söyle.", "note": "Yalnızca salatanın adı sayılır; genel \"salata\" veya sadece tek bir sebze ya da meyve adı kabul edilmez."},
  {"question_code": "09.05.235", "question": "Kafede sipariş edebileceğin bir kahve çeşidi ya da hazırlama yöntemi söyle.", "note": "Yalnızca kahve çeşidi veya hazırlama yöntemi sayılır; sadece \"kahve\" veya \"sıcak içecek\" yazılamaz."},
  {"question_code": "09.05.236", "question": "Bira bahçesinde sipariş edebileceğin bir bira markası ya da bira türü söyle.", "note": "Yalnızca bira markası veya bira türü sayılır; sadece genel \"bira\" yazılamaz."},
  {"question_code": "09.06.235", "question": "Türkiye'de ve Almanya, Fransa, Hollanda, Avusturya ve Belçika'daki Türk topluluklarında bilinen bir hamur işi ya da kurabiye söyle.", "note": "Sayılır: Türkiye'de veya Avrupa'daki Türk topluluklarında bilinen hamur işi, kurabiye ya da tatlı çeşidi. Sayılmaz: ekmek, pide, çorba, yemek çeşitleri ve genel kategori adları (örneğin \"börek\" yerine tek tek çeşit yazılmalı; \"hamur işi\" tek başına sayılmaz)."},
  {"question_code": "09.06.236", "question": "Türkiye'de ve Almanya, Fransa, Hollanda, Avusturya ve Belçika'daki Türk topluluklarında satılan bir çikolata barı, gofret ya da çikolata tableti söyle.", "note": "Sayılır: Türkiye'de veya Avrupa'daki Türk topluluklarında satılan çikolata barı, çikolatalı gofret ya da çikolata tableti. Sayılmaz: çikolata kutusu/bonbon, kakao tozu, fındık-kakao kreması (Nutella gibi) ve sadece marka adı olmayan genel \"çikolata\" ifadesi."}
]
```
