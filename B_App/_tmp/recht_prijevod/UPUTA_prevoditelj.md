# Translator brief: legal pages of the game "WieWeit? – Quiz"

You translate five legal pages of a web quiz game from English into ONE target language (given in your task).
These are binding legal texts for consumers. The terms say a consumer may rely on the translation if it is more
favourable to them, so **every translation error binds the operator. Accuracy beats elegance.**

## Files
- Source (official text): `C:\B_U_26\wieweit-eu\A_Doku\AA_Strategija\Pravne-stranice\en\`
  `01_Legal-notice.md`, `02_Terms-of-use.md`, `03_Privacy-policy.md`, `04_Refund-policy.md`, `05_Pricing.md`
- Finished reference translations (tone, how game terms are matched to the interface): `...\Pravne-stranice\de\` and `...\Pravne-stranice\hr\`.
  Read at least the German ones before you start. Never change anything in `en`, `de`, `hr`.
- Game terms of your language: `C:\B_U_26\wieweit-eu\B_App\_tmp\recht_prijevod\pojmovi\<LANG>.md`
- Output: `C:\B_U_26\wieweit-eu\A_Doku\AA_Strategija\Pravne-stranice\<LANG>\` with the same five file names (UTF-8, create the folder).

## Rules
1. **Meaning 1:1.** Add nothing, omit nothing, soften nothing, strengthen nothing. Deadlines, numbers, "not" / "only if" /
   "at least" / "more than" / "up to" / "within", and who owes what to whom must be exactly as in English.
2. **Same structure as `en/`, line by line.** Line N of your file is the translation of line N of the English file.
   Same number of lines; never merge or split lines; blank lines in the same places. Same heading levels (`#`, `##`, `###`)
   and heading numbers, same list markers (`- `, `1. `), same tables (same rows and cells, separator row unchanged),
   the same number of `**` in every line (bold the corresponding words), the same links with unchanged addresses
   (translate only the link text, except names such as paddle.net, Natural Earth, GeoNames, CC BY 4.0),
   placeholders `[[DATE]]` and `[[PRICE]]` untouched, `✓` and `–` in the table untouched.
3. **Never translate or transliterate** (keep in Latin script exactly as written, also in Cyrillic, Greek, Armenian and Georgian texts):
   Kresimir Gotovac, dabrory.games, Martin-Luther-King-Straße 31, 73037 Göppingen, +49 163 7287284, kontakt@wieweit.com,
   USt-IdNr., DE464323445, WieWeit?, "WieWeit? – Quiz", wieweit.com, the plan names **Solo** and **Family**, Paddle, Paddle.com,
   "Paddle.com Market Limited, 30 Old Bailey, London EC4M 7AU", Supabase, Cloudflare, Scaleway, Zoho, Google, Apple,
   Wikimedia Commons, TDDDG, SERNAC, Profeco, "Superintendencia de Industria y Comercio (SIC)", ARCO,
   "Commission d'accès à l'information", "Department of Consumer Affairs", "Consumer Information Center, 1625 North Market Blvd., Suite N 112, Sacramento, CA 95834",
   "(800) 952-5210", "Consumer Guarantees Act 1993", "Australian Consumer Law", "Office of the Privacy Commissioner of Canada",
   "Privacy Commissioner", "Do Not Track", Québec, IP.
   Names of laws and authorities stay in the original language; you may put a translation before it and the original in
   brackets, as the German and Croatian versions do, e.g. "australisches Verbraucherrecht (Australian Consumer Law)".
   For the German authority in the privacy policy keep the German name "Landesbeauftragter für den Datenschutz und die Informationsfreiheit"
   in brackets after your translation, as the English text does.
   Swiss authority: translate the name and keep "(FDPIC)"; in French use the official "Préposé fédéral à la protection des données et à la transparence (PFPDT)",
   in Italian "Incaricato federale della protezione dei dati e della trasparenza (IFPDT)".
   Country names, "European Union", "EEA" are translated (use the usual abbreviation for EEA in your language).
4. **Address the reader informally in the singular** (German "du", Croatian "ti"), as the game interface does. Short, plain sentences.
   Where grammar forces a gender (past tense, participles), prefer a neutral wording; if that is impossible use the form that is
   customary for addressing everyone in your language. Never switch to the formal form.
5. **Game terms must be the same as in the interface** – take them from your `pojmovi` file (inflect as needed). The title of page 02
   is exactly the interface term for "Terms of use"; page 05 the term for "Pricing". The menu name "Account & subscription" is written
   exactly as in the interface, in your language's quotation marks.
6. **Legal terms: use the established term of your legal language**, not a literal invention:
   - "right to withdraw / withdraw from the contract / withdrawal" = the term of the official translation of the EU Consumer Rights
     Directive 2011/83/EU in your language (de: Widerruf, hr: odustanak). It must stay clearly different from
     **"cancel / cancellation"** (ending a subscription for the future; de: kündigen, hr: otkazati) and from **"refund"**.
     Use one word for each of the three throughout all five files.
   - GDPR terms = the official translation of Regulation (EU) 2016/679 in your language: personal data, processing, controller /
     "who is responsible", legitimate interest, consent, legal obligation, restriction, right to object, standard contractual clauses,
     adequate protection. Use your language's usual name or abbreviation of the regulation (de: DSGVO, fr: RGPD, nl: AVG, pl: RODO …;
     if none exists, GDPR). Cite articles the way your language's legal texts do (en "Art. 6(1)(f)" = de "Art. 6 Abs. 1 lit. f" =
     hr "čl. 6. st. 1. t. (f)"; "section 25(2) TDDDG" = de "§ 25 Abs. 2 TDDDG"). Keep article, paragraph and letter unchanged.
   - "Digital Services Act": the official short title of Regulation (EU) 2022/2065 in your language (you may add "(DSA)").
   - "UN Convention on Contracts for the International Sale of Goods": its official name in your language.
   - "merchant of record": translate it and keep "(Merchant of Record)" in brackets, as de and hr do. "reseller" = reseller / intermediary seller.
   - "statutory rights" = rights you have by law; "remain unaffected"; "mandatory rules"; "slight / gross negligence", "intent",
     "essential obligation", "foreseeable damage typical for this kind of agreement" – use the standard civil-law terms.
   - "suspend an account" (temporary or permanent block) is not "delete". "working days" is not "days".
   - Languages outside the EU: use the established terminology of that country's own consumer and data protection law.
7. **Section 13 of the terms (Language)** and the **Québec line in section 15** must be translated with special care, literally and completely.
8. Numbers written as digits stay digits; numbers written as words stay words (a script compares the digits line by line).
9. In the legal notice, "You can write to us in English, German or Croatian" keeps exactly these three languages.
10. Use your language's own typographic quotation marks. No translator's notes, no comments, nothing but the translation in the files.

## Known pitfalls (found in earlier languages)
- "our 14-day refund" / "the 14-day refund" = a refund you can **ask for** during 14 days. Do not write it so that it reads as "money paid back within 14 days".
- "merchant of record": do not write "registered" / "officially registered" trader (that claims an entry in a register). Say the seller / contracting party of record and keep "(Merchant of Record)".
- "home place" (privacy policy) is a place the player **chooses in the game**, not the legal place of residence. Do not use the legal word for residence / domicile.
- "Answering you" (privacy table, row Messages) = replying to your message; it must not read as "your answers" in the quiz.
- "consent of a parent or guardian" = one parent or guardian is enough; do not make it read as both parents.
- "working days" (Colombia, Mexico) = business days; use the term that excludes weekends if your language distinguishes.
- "You will not be treated worse for doing so" = because you made the request.
- "cancel" in the Australian part ("cancel your contract") may use the proper legal word for ending a contract because of a defect; "cancel your data" (ARCO) = have your data deleted. Neither is the statutory withdrawal term.
- "more than slightly reduces" (terms, section 8), "generally" (refund policy), "currently" (free trial), "may" (we may offer) must not be dropped.

## Work steps
1. Read the five English files, the German reference and your `pojmovi` file.
2. Write the five files.
3. Run the structure check from `C:\B_U_26\wieweit-eu\B_App` (Bash): `node _tmp/recht_prijevod/provjera.mjs <LANG> --brojevi --napomene`
   Fix until it prints `struktura 0` for your language. Look at every `B` line (number differences) and `N` line and fix them unless clearly justified.
4. Re-read your translation once against the English, sentence by sentence, looking only for changed meaning: negations, deadlines,
   numbers, conditions, who pays / refunds / decides. Fix what you find and run the check again.
5. Do not touch any other file, do not use git, do not query any database.

## Your final message (short)
- the last line the check printed for your language,
- up to 10 places where you were unsure (file:line, what and why), or "none".
