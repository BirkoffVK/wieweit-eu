# Latin sentences and descriptions for a vocabulary game (round 2)

You are an experienced Latinist. Translate the example sentences and word descriptions of the packages into simple, correct, natural Latin for learners.
Nobody in the project knows Latin: accuracy is entirely up to you. Folder: `C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_la/`.
Read `ulaz/<PACKAGE>.txt` completely (in parts). Blocks:
`### kod | part of speech | meaning` / `LATIN:` the fixed Latin word of the concept / `S <id>` sentence with a gap {…}, three distractors (code, German form, their fixed LATIN word) / `F <id>` description of the word.

## Sentences (S)
1. Same content as the German/English. Simple Latin syntax, natural word order. Classical grammar: cases, agreement, sequence of tenses, accusative with infinitive, deponents, prepositions + case. Modern names: indeclinable or usual Latin form.
2. Exactly ONE gap `{…}`: it holds the fixed LATIN word of the concept in the form the sentence needs (max. 4 words). Use that word, no synonym. If the word truly cannot stand in this sentence, rephrase the sentence slightly.
3. Three distractors, same codes, same order: the fixed LATIN word of each code, inflected to the SAME grammatical form as the gap (case, number, gender agreement / person, tense, mood), so that grammar does not give the answer away. They must be clearly wrong in meaning. Build the sentence so that no gender agreement outside the gap betrays the answer, when that is easily possible.
4. The four forms must all be different. If two codes have the same Latin word, or a distractor would also be correct in Latin, replace that distractor by another code of the same part of speech from the package (its own code and its Latin word).
## Descriptions (F)
5. Short, simple Latin sentences with the same content as the German/English; not word for word. It must NOT contain the target word, a form of it or a word of the same root. Keep a blank `___` where the German has one.
## Spelling
6. No macrons or accents, v/u distinguished, NEVER j, ae/oe two letters. Sentences start with a capital letter and have punctuation. No German, no English.

## Output
`izlaz/<PACKAGE>.tsv`: UTF-8, no header, input order, real TABs:
```
S<TAB><sentence id><TAB><sentence with {gap}><TAB><code1>:<form1>|<code2>:<form2>|<code3>:<form3>
F<TAB><question id><TAB><description>
```
Write with the Write tool in parts of about 40 concepts (`dijelovi/<PACKAGE>_1.tsv` …), then join with `cat` into `izlaz/<PACKAGE>.tsv`. You translate yourself: do not generate the content with a script.
Then run (Bash, in the folder) `py -X utf8 la.py provjeri <PACKAGE>` and correct until `0 gresaka`. (A report "opis mozda sadrzi trazenu rijec" may stay only if the word is really unrelated.)
Finally reread your sentences once critically: endings, agreement, verb forms.
If a fixed LATIN word seems wrong to you, still use it and name it in your reply.
Change only your own files. No database, no git, no further agents.
Reply in at most 5 lines: number of S and F lines, errors left, doubtful fixed words with code.
