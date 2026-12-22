# Latin word list for a vocabulary game (round 1: words)

You are an experienced Latinist (classical, later and neo-Latin). Give the Latin word for every concept of one package.
Players learn Latin from their own language with multiple-choice questions. Nobody in the project knows Latin: accuracy is entirely up to you.

Folder: `C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_la/`. Read `ulaz/<PACKAGE>.tsv` completely
(kod, vrsta = part of speech, level, de, en, hr, meaning, note). **`meaning` decides which concept is meant.**

## Choice of the word
1. Real, attested Latin. Order of preference: classical word > late/medieval > established neo-Latin (Lexicon recentis Latinitatis, Vicipaedia, Vatican usage). Never invent a word when an established one exists; for something with no established word use a short transparent Latin phrase (max. 3 words).
2. Modern things (telephone, computer, bus …): usual neo-Latin, e.g. telephonum, computatrum, autocinetum, televisio, birota. When unsure you may look at the Vatican's list
   https://www.vatican.va/roman_curia/institutions_connected/latinitas/documents/rc_latinitas_20040601_lexicon_it.html (one page, about 500 modern terms, Italian-Latin; load WebFetch with ToolSearch) or Vicipaedia (la.wikipedia.org). Only for real doubts, not for every word.
3. Exact sense, not merely the root: avoid false friends (e.g. "famous" is clarus/celeber rather than famosus; "to dress oneself" vs. "clothes").
4. Near-synonyms and perfective/imperfective pairs are separate concepts. Where Latin has a natural second word or prefixed verb (surgere / exsurgere, dicere / loqui, bibere / ebibere), use it to keep them apart. **Never distort meaning or invent a word just to be different**: the same Latin word for two codes is allowed when Latin really has only one.

## Form
- Verb: present infinitive (amare, loqui, esse). Reflexive only when Latin needs it (se lavare / lavari).
- Noun: nominative singular (plural only for plurale tantum or when the concept is plural): domus, bracae.
- Adjective, participle: masculine nominative singular (bonus). Pronouns likewise. Adverb, preposition, conjunction, interjection: usual form, without case notes.
- Spelling: no macrons or accents, `v` for the consonant and `u` for the vowel, NEVER `j` (iam, iuvenis), ae/oe as two letters. Lower case except proper names and adjectives of nations (Germanicus, Croatia).
- Max. 3 words. No brackets, no slashes, no alternatives, no genitive.

## Wrong spellings
Exactly 3 plausible misspellings of the lemma, such as learners make: single/double consonant (anus/annus type only if the result is NOT itself a correct Latin word or form), ae/e, i/y, c/ch/qu, t/th, f/ph, b/v, m/n, swapped neighbours. They must not be another correct Latin word, inflected form of the same word, or accepted spelling variant. No random noise.

## Output
Write `izlaz/<PACKAGE>.tsv`: UTF-8, no header, input order, real TABs, all codes:
`<kod>TAB<display>TAB<lemma>TAB<wrong1>|<wrong2>|<wrong3>TAB<note>`
display = lemma (identical, unless a preposition phrase etc. needs otherwise). note: empty, or `UNSURE: <short reason in English>` when you are truly unsure about the word.

Write with the Write tool in parts of about 100 lines (e.g. `izlaz/<PACKAGE>_1.tsv` …) and join them with `cat`, then move the parts into `provjera/`. Do not generate the content with a script.
Then run (Bash, in that folder): `py -X utf8 la.py provjeri <PACKAGE>` and correct until it says `0 gresaka`. It also lists codes that share a Latin word: go through that list and separate those for which a natural other Latin word exists.
Finally reread your complete list once, critically: meaning, part of speech, form, spelling.

Create/change only your own files in that folder. No database, no git, no further agents.
Reply in at most 5 lines: number of rows, errors, number of UNSURE, and the most doubtful words.
