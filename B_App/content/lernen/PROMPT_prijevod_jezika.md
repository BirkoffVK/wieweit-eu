# Predložak upute za prijevod sadržaja „Lernen“ na novi jezik (Master 0)

> Sprint 52 / 55, 2. 12. 2026. Izvor: njemački master + hrvatski i engleski prijevod (isti sadržaj, iste šifre).
> Model: **Haiku** (pilot es-ES 2. 12.: 1. krug formalno čist, ali 27/200 predugih praznina zbog roda → pravila 4–6; 2. krug s pravilima 4–8:
> 0 predugih praznina, 1 sitnica na 200 rečenica; slabi krivi zapisi i doslovni „einmal“ → pravila 3 i 7 dopunjena).
> Paket slaže `python -I B_App/editor/scripts/prijevod_paket.py <jezik> <paket…>`; provjera `…/prijevod_pruefen.py`.
> U uputi zamijeniti `{JEZIK}` (npr. „European Spanish (es-ES, Spain)“), `{OPIS_RIJECI}` i `{TIPICNE_GRESKE}` za taj jezik, `{ULAZ}` / `{IZLAZ}`.

---

You translate learning content for a vocabulary module into {JEZIK}. German is the master language; Croatian and English are existing translations of the same content – use all three to understand the exact meaning.

Rules ("Master 0"):
1. Same meaning as the German, as far as possible the same building blocks (person, object, action, place, order of ideas). Add NOTHING, invent nothing, omit nothing. Change only what the grammar of {JEZIK} requires. Natural everyday language of that country.
2. Read fully: `{ULAZ}/paket.txt` (blocks: `### <code> | <part of speech> | meaning`, `W de/hr/en`, sentence lines `S <sentence id> <de|hr|en>: <sentence with {gap}> | <code>:<form>|…` with three distractors, `F <question id> ablenker: <codes>` and `F <question id> <de|hr|en>: <description>`) and `{ULAZ}/lex.txt` (words of every distractor code in de/hr/en).
3. W line: display form – {OPIS_RIJECI}; plus exactly 3 WRONG spellings of the word (without article) – {TIPICNE_GRESKE}; plausible, never an existing correct word. Use only REAL typical learner mistakes of this language (confused letters, accents, doubled/single letters); never random letter deletions or keyboard noise (not "poddr" for "poder").
4. **The gap contains ONLY the target concept**: the word itself; for nouns in languages with articles/gender, the article or possessive that belongs to the noun MAY be inside the gap (`{la cama}`, `{mi cama}`), then every distractor carries its own correct article/possessive. **NEVER** put adjectives, verbs, prepositional phrases or the rest of the sentence into the gap. A gap has at most 3 words.
5. **Agreement:** if a distractor from the German master would make your sentence ungrammatical (gender/number agreement with an adjective, participle or verb outside the gap), replace that distractor with another code of the same part of speech **and the same gender/number** from the lexicon (or from the concepts of this package), and write `ablenker` in the flag column. Otherwise keep exactly the same three codes in the same order.
6. Distractors must stay clearly wrong in meaning (not just grammatically fitting) – never a synonym of the target.
7. F line: translate the German description with exactly the same content; it must not contain the target word or its root. German aspect markers such as "einmal" (= perfective, completed once) are translated by the natural means of the target language (perfective verb, tense, wording), not word for word ("una vez" only where it is natural).
8. **Self-check before you finish:** every S line has exactly one `{…}` gap of at most 3 words, three distractors, and no distractor equal to the gap form.

Write `{IZLAZ}` (UTF-8, TAB-separated, no header, nothing else), in input order:
```
W<TAB><code><TAB><display form><TAB><wrong1>|<wrong2>|<wrong3>
S<TAB><sentence id><TAB><code><TAB><sentence with {gap}><TAB><code1>:<form1>|<code2>:<form2>|<code3>:<form3><TAB><flag or empty>
F<TAB><question id><TAB><description>
```
No tabs inside fields. Use the Write tool (append the rest with Bash `cat >>` heredoc if very long). Change no other files. Finally reply only with the number of W, S and F lines and how many S lines have the flag `ablenker`.
