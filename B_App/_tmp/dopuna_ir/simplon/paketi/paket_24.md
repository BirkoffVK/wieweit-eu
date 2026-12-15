# Package 24 – long answer lists for a quiz game (Turkey and Turkish diaspora)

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
  {"question_code": "16.04.71", "question": "Bilgisayar veya dizüstü bilgisayar üreten ya da geçmişte üretmiş bir marka söyle.", "note": "Yalnızca bilgisayar veya dizüstü bilgisayar üreten marka adları sayılır; yalnızca telefon veya tablet üreten markalar, ürün adları ve bileşen üreticileri (ör. Intel, AMD) kabul edilmez."},
  {"question_code": "16.05.70", "question": "Internet üzerinden film veya dizi izletebilen bir video akış hizmeti söyle.", "note": "Abonelik veya ücretsiz içerik sunan çevrimiçi video hizmetleri sayılır; canlı TV kanalları, YouTube ve korsan siteler kabul edilmez, TV kanallarının çevrimiçi arşivleri (ör. Mediathek) ise sayılır."},
  {"question_code": "16.06.70", "question": "Wi-Fi, Bluetooth veya bir uygulama üzerinden uzaktan açılıp kapatılabilen ya da ayarlanabilen bir ev cihazı söyle.", "note": "Cihazın türü (ör. akıllı ampul) yazılmalıdır; yalnızca marka adı (ör. Philips, Samsung) kabul edilmez, ayrıca yalnızca bilgisayar veya telefon gibi uzaktan kontrol edilmeyen cihazlar sayılmaz."},
  {"question_code": "17.05.70", "question": "Yılbaşı gecesine ait bir gelenek, yiyecek, içecek ya da ritüel söyle.", "note": "Sayılır: Almanya, Avusturya, Hollanda, Belçika, Fransa veya Türkiye'de yılbaşı gecesiyle bağlantılı şeyler. Sayılmaz: yerler, kişiler ve yalnızca \"yılbaşı\" gibi genel kavramlar."},
  {"question_code": "17.05.71", "question": "Türkiye'de veya Almanya, Avusturya, Hollanda, Fransa ve Belçika'daki Türk düğünlerinde görülebilen bir gelenek ya da ritüel söyle.", "note": "Sayılır: düğün öncesinde, düğünde veya sonrasında yapılan gelenekler ve törenler; yemekler, yerler ve kişiler (gelin, damat, şahit vb.) sayılmaz."}
]
```
