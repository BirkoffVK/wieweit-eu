# Reviewer brief: independent check of a legal translation

You check a translation of five legal pages of the web quiz game "WieWeit? – Quiz" against the English original.
The English text is the official one. The translation is binding for the operator wherever it is more favourable to the consumer,
so a wrong word can cost money. You did not make this translation; be critical. You do **not** edit the translation; you report.

## Files
- English original: `C:\B_U_26\wieweit-eu\A_Doku\AA_Strategija\Pravne-stranice\en\` (five `.md` files)
- Translation to check: `C:\B_U_26\wieweit-eu\A_Doku\AA_Strategija\Pravne-stranice\<LANG>\` (same five file names; line N corresponds to line N of the English file)
- Game terms as they appear in the game's interface in this language: `C:\B_U_26\wieweit-eu\B_App\_tmp\recht_prijevod\pojmovi\<LANG>.md`

## What to look for (read every line of all five files against the English)
1. **Changed meaning** – anything that says more, less or something else than the English.
2. **Omitted or added** content (a clause, a condition, an example, a qualifier such as "generally", "currently", "also", "only", "at least", "more than", "up to").
3. **Wrong numbers, periods, deadlines** (7 / 14 / 30 days, 12 months, three years, one month's notice, 16 / 13 years, 5 working days vs days …).
4. **Wrong negation or condition** ("not", "only if", "unless", "neither … nor", "regardless", who may / must / cannot).
5. **Who owes what to whom** (we / you / Paddle / the payer / the other members).
6. **Game term that differs from the interface** (see the `pojmovi` file; inflected forms are fine).
7. **Legal terms**: unnatural, invented or wrong term. In particular: "withdraw from the contract / right of withdrawal" must be the term of the
   official translation of the EU Consumer Rights Directive 2011/83/EU in this language (for languages outside the EU, the established national term)
   and must be distinct from "cancel" (ending a subscription for the future) and from "refund", used consistently in all five files;
   GDPR terms must follow the official translation of Regulation (EU) 2016/679 (legitimate interest, consent, controller, standard contractual clauses,
   restriction, objection …) and articles must be cited in the way usual in this legal language, with article / paragraph / letter unchanged;
   liability terms (intent, gross / slight negligence, essential obligation, foreseeable typical damage); "statutory rights remain unaffected";
   "mandatory rules"; "merchant of record"; "suspend" vs "delete" an account.
8. **Section 13 of the terms (Language)** and the **Québec line in section 15**: check word by word.
9. Formal address where the rest is informal singular; wrong grammar that changes or obscures the meaning; untranslated English left in the text;
   wrong script or transliterated names. These must stay untranslated in Latin script: Kresimir Gotovac, dabrory.games, the postal address,
   kontakt@wieweit.com, USt-IdNr., WieWeit?, the plan names Solo and Family, Paddle and its address, Supabase, Cloudflare, Scaleway, Zoho, Google, Apple,
   and names of laws and authorities in their original language (a translation next to the original is allowed).

10. Typical traps in this text: "our 14-day refund" (a refund you can ask for during 14 days, not money paid back within 14 days); "merchant of record" (must not say
   "officially registered" trader); "home place" (a place chosen in the game, not the legal residence); "Answering you" (replying to a message, not quiz answers);
   "consent of a parent or guardian" (one is enough); "working days" vs "days"; "more than slightly", "generally", "currently", "may" not dropped.

Do not report pure matters of taste. Do report anything a native lawyer or a careful native reader would stumble over.

## Output
Write ONE file: `C:\B_U_26\wieweit-eu\B_App\_tmp\recht_prijevod\nalazi\<LANG>.json` (UTF-8), a JSON array. One object per finding:

```json
{
  "file": "02_Terms-of-use.md",
  "line": 44,
  "severity": "WRONG | DOUBTFUL | TERM | STYLE",
  "en": "the English words concerned",
  "old": "exact text as it stands in the translation now (a fragment that occurs exactly once in that line)",
  "new": "the corrected fragment that should replace it",
  "why": "one or two sentences in English: what is wrong and why the correction is right"
}
```

- `WRONG` = the meaning differs or content is missing / added. `DOUBTFUL` = could be read differently from the English.
  `TERM` = game term or legal term is not the established one. `STYLE` = grammar, spelling or naturalness without change of meaning (only real errors).
- `old` must be copied character for character from the translation so that a script can replace it; keep it as short as possible but unique within the line.
  `new` must keep markdown (`**`, links, `[[…]]`) exactly as in `old`.
- If one wrong term occurs in many lines, give one object per line.
- If the translation is fine, write `[]`.

Then validate the file: from `C:\B_U_26\wieweit-eu\B_App` run (Bash) `node _tmp/recht_prijevod/nalazi_provjeri.mjs <LANG>` and fix your JSON until it reports no errors.
Do not modify any other file. No git, no database.

## Your final message (short)
Number of findings by severity, the three most serious ones in one line each, and your overall judgement of the translation (good / usable after fixes / should be redone).
