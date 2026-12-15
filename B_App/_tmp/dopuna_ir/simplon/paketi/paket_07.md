# Package 07 – long answer lists for a quiz game (Turkey and Turkish diaspora)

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
  {"question_code": "06.02.71", "question": "Bahçede kullanılan, elektrikle veya aküyle çalışan bir makine söyle.", "note": "Sayılır: elektrikli veya akülü bahçe makineleri; sayılmaz: benzinli veya motorlu makineler, el aletleri (kürek, makas, tırmık) ve ev içi aletler."},
  {"question_code": "06.03.70", "question": "Bir inşaatta kullanılan, topraktan veya kayadan çıkan doğal bir hammadde söyle.", "note": "Sayılır: toprak veya kayadan doğrudan çıkarılan doğal malzeme; sayılmaz: çimento, tuğla, cam, beton gibi işlenmiş ürünler ve metal cevherleri."},
  {"question_code": "06.03.71", "question": "İnşaatta kullanılan bir ahşap ürün söyle.", "note": "Sayılır: ağaçtan veya ahşap liflerinden yapılmış inşaat malzemesi ya da yapı elemanı; sayılmaz: ağaç türleri (çam, meşe), kağıt ürünleri ve sadece mobilya."},
  {"question_code": "06.04.70", "question": "Duvara dübelle sabitlenen bir eşyayı söyle.", "note": "Duvara dübel ve vidayla monte edilen sabit bir eşya sayılır; elle taşınan eşyalar ve sadece çivi ile asılan küçük şeyler sayılmaz."},
  {"question_code": "06.05.70", "question": "Bir inşaat sahasında kullanılan bir makine veya cihazı söyle.", "note": "Şantiyede kullanılan makine, araç veya alet sayılır; fabrika makineleri ve ev aletleri sayılmaz."}
]
```
