Repair pass for the Mexican Spanish of the quiz game "WieWeit?". `naslovi.txt` lists titles and characters that the translator left in English. Many are correct that way, but some have a well-known title in **Mexico / Latin America** that a Spanish-speaking player would type (Two Mules for Sister Sara → Dos mulas para la hermana Sara; The Sandlot → Nuestra pandilla; Fast Five → Rápidos y furiosos 5in control).

Read the whole file, think about every row, and write `izlaz_99_naslovi.txt` in the same folder (Write tool), TAB between fields:

Q	<code>	<question>	<limits>     (copy the Q line exactly as it is)
<number>	<Spanish title>	<English title; other alias>

- Only rows that change. The English title is always the first alias. An empty line between questions.
- Only titles really used in Mexico/Latin America (not Spain; a Spain title at most as an extra alias). **Not sure → leave the row out.** Never invent a literal translation.
- If in Mexico people say the English title just as often, leave the row out – unless the Spanish title is also really known.
- The number belongs to the name in the same row of `naslovi.txt`. Do not use two equal Spanish titles in one question.

No web, no scripts for translating, never delete files, never write to `/tmp`, touch no other file. Answer in one line: number of changed rows per question.
