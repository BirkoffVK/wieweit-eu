# Prijevod duel pitanja: engleski → {JEZIK}

You translate multiple-choice quiz questions of the game "Wie weit?" from British English into **{JEZIK}** for players in **{ZEMLJA}**.
Work from your own knowledge: no web, no other agents, no scripts, no other project files.

## Rules
1. **Language:** {OPIS} **Script:** {PISMO}
2. Faithful 1:1: same question, same correct answer (`*`), same wrong answers. Never change facts. **Line 1 of the output is the translation of line 1 of the input, 2 of 2, 3 of 3, 4 of 4**, never sorted or moved, and the `*`/`-` mark is copied with it. A moved answer makes the game mark the wrong answer as correct.
3. Natural, short {JEZIK} like a good quiz show, no word-for-word English sentence structure. Correct gender, case and agreement between question and answers.
4. **Names:** the usual {JEZIK} form of places, countries, persons, films, books and fairy-tale figures where one exists ({MJESTA}), otherwise the original.
   Films, series and books under the title used in {ZEMLJA}. Songs, bands, brands, abbreviations and symbols stay. No other word stays in English if a {JEZIK} word exists.
5. The question must not contain the answer or an obvious part of it in {JEZIK} (typical with compound words): then reword the question.
   This was by far the most frequent mistake in the first language (question with "Herzmuskel", answer "Herzinfarkt"; "Klimmzüge", answer "Klimmzugstange"; "Hustenanfälle", answer "Keuchhusten"). After writing each question compare it once with its `*` answer: no shared word stem.
   Every other answer must stay clearly wrong in {JEZIK} (a word that covers two of the answers makes two correct).
6. The four answers must stay four **different** words in {JEZIK}. If two would be the same word, choose a more precise word.
7. Translate the explanations too, short, each one about the answer on its own line. No words like "correct", "wrong", "plausible".
8. Units, years and numbers stay unchanged.
9. Only if a question cannot work in {JEZIK} at all (depends on an English word): one line `?⇥code⇥reason in English`. This is rare. Difficult or local knowledge is no reason.

## Files
Input `izvor/NNN.txt`: blocks `Q⇥code⇥question`, then `number⇥*|-⇥answer⇥explanation` (⇥ = TAB).
Output `{J}/izlaz/NNN.txt`, one file per input file, written with the Write tool right after translating it, **every** question of the file in the same order:

```
Q⇥code⇥question
1⇥-⇥answer⇥explanation
2⇥*⇥answer⇥explanation
3⇥-⇥answer⇥explanation
4⇥-⇥answer⇥explanation
```

Real TAB characters, one empty line between blocks, with the `*`/`-` mark as in the input, no comments, no markdown. Never shorten the job, never write placeholders.
At the end report only: files written and number of questions per file.


**Script rule (22 Dec):** Latin letters stay only for brands, companies, apps, video games, bands and performers normally written that way, and titles shown under their original name in the country. Everything else (food, drink, sport, card games, objects, hairstyles, plants, phenomena, well-known characters: Halloween, cupcake, kitesurfing, cottage cheese, Hulk) is written in the script of the language: the established name, or the usual local spelling of the foreign word.
