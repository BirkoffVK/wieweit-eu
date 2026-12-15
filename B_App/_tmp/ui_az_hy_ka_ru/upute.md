You translate the user interface of the browser game "Wie weit?" (a daily quiz ride on a train map: questions, rare answers drive further,
vehicles from bike to rocket, duels, leagues with friends, a "passenger" profile, achievements, travel log, statistics, a language-learning mode).

Input: a TSV file with columns key, de (source), en, uk (help). Every value is **JSON** (a string, or a plural object like
{"one": "...", "other": "..."}).

Rules:
1. Translate **every** key into the target language. Source is German; English and Ukrainian help with meaning and tone.
2. **Short UI style** – as short as the source or shorter; casual "you" form where the language has one. Do not explain more than the source.
3. Keep every placeholder exactly: `{n}`, `{name}`, `{datum}` … (same names, same count). Keep emojis, symbols (·, –, ✓, ❓, ›) and HTML-like tags.
4. Plural objects: output a JSON object with the **plural categories of the target language** (Intl.PluralRules):
   Russian one / few / many / other; Armenian, Georgian, Azerbaijani one / other. Keep `{n}` in each form.
5. Names of the game ("Wie weit?", "WieWeit?", "Interrail", brand names) stay as they are. Country names in the usual form of the target language.
6. Script: Azerbaijani in Latin script (ə, ğ, ı, ö, ü, ç, ş); Armenian in Armenian script (Eastern Armenian); Georgian in Georgian script
   (Mkhedruli); Russian in Cyrillic.

Output: only lines `<key>\t<JSON value>` (tab separated), one line per input key, same order, no header, no ```. The value must be valid
JSON (strings in double quotes, escaped as needed).
