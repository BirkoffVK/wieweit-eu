# en-GB ed_02 – review of one Katalog group for British players

You prepare the Katalog questions of ONE group for the target group **en-GB** (English language, players in the United Kingdom:
England, Scotland, Wales, Northern Ireland). Source: the German edition ed_02 (de-DE) with a machine English translation.
The game: a question like "Name a Premier League club" is shown; the player types answers; every answer on the list counts, rare answers
score more. The list must therefore be **complete and correct for a British player**, and the question must make sense to a Brit.

Input file: {IZVOZ}   (TSV, UTF-8)
- Line `#`: `#  frage_code  subgroup  ease(1–10, higher = easier)  geltung  de_question  en_question  de_limits  en_limits`
- Answer line: `frage_code  antwort_code  aktiv(1/0)  de_name  de_aliases(|)  pv(popularity)  en_name  en_aliases(|)`

Output file: {IZLAZ} – write ONLY this file, with the Write tool. No other files, no helper scripts, no temp files. Write every line yourself.

## What to decide for each of the 7 questions
1. **Keep or replace.** Would an average British adult understand the question and know at least 3–5 answers?
   - International / general topics → keep (European capitals, chemical elements, kitchen utensils, dog breeds, Premier League clubs).
   - German/DACH-only topics a Brit would not know (towns on the Isar, German states, Bundesliga 2, Tatort, German number plates,
     German dialects, German chancellors, DACH bank holidays, German TV shows) → `NE_KOPIRATI` and write a **British replacement question
     in the same subgroup** (same idea, British content: towns on the Thames/Severn, counties, Championship clubs, British TV detectives,
     UK bank holidays, prime ministers, British dialects …).
2. **Question text (en).** Natural British English, everyday wording, no jargon. Fix the machine translation if needed. Keep the limits (`grenzen`)
   short and clear, in English.
3. **Answer names (en).** The form used in the UK: Munich, Cologne, Vienna (established English exonyms); otherwise the original name
   (Regensburg, not "Ratisbon"). British vocabulary and spelling: crisps, aubergine, courgette, mobile phone, tyre, aluminium, colour,
   jewellery, mum. Capitalise like the source list. Never invent translations of proper names.
4. **Aliases (en).** What a British player might type for the same answer: US spelling/terms (eggplant, zucchini, cell phone, color),
   common short forms (Man Utd, Spurs), colloquial words actually used in the UK (telly → only if it is the same answer). No German words
   as aliases. Case, punctuation and small typos are forgiven by the game – do not add those.
5. **Duplicates.** Two answers that are the same thing in English (e.g. two German words both = "toothache") → exclude the second (`X`).
6. **Wrong answers.** An answer that is wrong or meaningless in English → exclude (`X`) with a reason. A correct but rare answer stays.
7. **Missing answers.** If a kept question misses answers a British player would obviously give (e.g. "Name a supermarket chain" without
   Tesco), add them (`+`), with a popularity level.

Popularity levels for new answers (how many Brits would think of it): A very common · B common · C medium · D rare · E very rare · F obscure.

## Output format (one instruction per line, fields separated by ` | `)
```
# <frage_code> | OK
# <frage_code> | NE_KOPIRATI | <short reason>
F <frage_code> | <en question> | <en limits>                       (only if the English question or limits change)
A <antwort_code> | <en name> | <aliases separated by ;>           (only if en name or aliases change; give the full new alias list)
X <antwort_code> | <reason>                                        (exclude in en-GB)
+ <frage_code> | <level A–F> | <en name> | <aliases ;> | <de name>  (new answer for a kept question)
Q NEU<n> | <subgroup> | <ease 1–10> | <geltung, e.g. laender:GB> | <de question> | <en question> | <en limits>
<level A–F> | <en name> | <aliases ;> | <de name>                   (answer lines of the new question, directly below Q)
```
- Every question of the input gets exactly one `#` line (7 lines). Then its `F/A/X/+` lines.
- Each `NE_KOPIRATI` question gets one replacement `Q NEU<n>` in the same subgroup (n = 1, 2 … within your file).
  A replacement question needs **at least 30 answers** (open everyday topics 60+), complete for closed sets (all 48 ceremonial counties,
  all 20 Premier League clubs of 2025/26 …). Only facts you are sure of. The `de` question is a faithful German version of the en question
  (the German master); `de name` = German form of the answer (often identical).
- Unchanged answers need no line at all (the machine translation is then accepted). Review every answer anyway.

## At the end
Reply with one line: `<group>: kept k, replaced r (new answers n), names changed a, excluded x, added p`.
