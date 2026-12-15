# Package 23 – long answer lists for a quiz game (Turkey and Turkish diaspora)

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
  {"question_code": "16.02.70", "question": "Fotoğraf veya video yayınladığın bir uygulamayı ya da platformu söyle.", "note": "Sadece fotoğraf veya video yayınlamaya yarayan uygulamalar veya platformlar sayılır; sadece mesajlaşma uygulamaları (ör. WhatsApp sohbetleri) ve sadece bir ülkede kullanılan yerel programlar sayılmaz."},
  {"question_code": "16.02.71", "question": "Görüntülü görüşme yapabildiğin bir hizmet veya uygulama söyle.", "note": "Görüntülü arama veya görüşme özelliği olan, bilinen bir uygulamanın ya da internet hizmetinin adı; sadece sesli arama, e-posta veya bir cihaz adı kabul edilmez."},
  {"question_code": "16.03.70", "question": "Bir video oyunundaki bir karakter söyle.", "note": "Bir video oyununda yer alan bir karakterin adı olmalı; oyunun kendi adı, oyuncu, oyun türü veya şirket adı kabul edilmez."},
  {"question_code": "16.03.71", "question": "1980'lerde ilk kez yayımlanmış bir video oyunu söyle.", "note": "Oyunun ilk yayım yılı 1980–1989 arasında olan adı; sonraki yıllarda çıkan yeniden yapımlar (remake) ve devam oyunları kabul edilmez."},
  {"question_code": "16.04.70", "question": "İnternet adresinin sonunda görebileceğin bir uzantı söyle.", "note": "Alan adının sonundaki uzantı (ör. .com, .tr) olmalı; ikinci düzey ad (ör. google) veya tam web adresi kabul edilmez, nokta yazmak zorunlu değildir."}
]
```
