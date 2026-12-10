-- Sprint 72-11 (8. 12. 2026): nazivi u adminu – jedan pojam za AI (de „KI“, en/hr „AI“; prije LLM / KI / AI izmiješano),
-- putanje na jeziku sučelja (hr „Inhalte › Fragen“ → „Sadržaj › Pitanja“), „Šest područja“ (bilo „Pet“, nabraja šest),
-- hr „Freundesligen“ → „lige prijatelja“, K1/K2 s nazivom. Ključevi KI-prompta (admin.llm_prompt_kod, admin.p_*, admin.auch) se ne diraju.
begin;

update public.ui_texte t set wert = to_jsonb(v.w), veraltet = false, geaendert = now()
  from (values
    ('admin.llm_hilfe', 'KI-Hilfe'),
    ('admin.vorschlag_llm', 'Vorschlag KI'),
    ('admin.llm', 'KI'),
    ('admin.llm_antwort_platzhalter', 'Antwort der KI hier einfügen (eine Zeile pro Eingabe)'),
    ('admin.prompt_kopiert', '{gruppe}: Prompt mit {n} Eingaben kopiert{rest}. In die KI einfügen, Antwort unten einfügen, dann „Anwenden“.'),
    ('admin.angewendet', '{gruppe}: {n} angewendet (Vorschlag KI), {dich} für dich zum Prüfen'),
    ('admin.llm_hinweis', '– Prompt kopieren → in die KI einfügen → Antwort hier einfügen → Anwenden'),
    ('admin.ed_k1', 'Geltung (K1)'),
    ('admin.ed_k2', 'Antwortart (K2)'),
    ('admin.app_hilfe_intro', 'Sechs Bereiche – auf dem Handy unten, am Computer links. Ein ⓘ erklärt jede Seite in einem Satz.')
  ) as v(k, w)
 where t.bereich = 'admin' and t.sprache = 'de-DE' and t.schluessel = v.k;

update public.ui_texte t set wert = to_jsonb(v.w), veraltet = false, geaendert = now()
  from (values
    ('admin.llm_hilfe', 'AI help'),
    ('admin.vorschlag_llm', 'AI suggestion'),
    ('admin.llm', 'AI'),
    ('admin.llm_antwort_platzhalter', 'Paste the AI’s answer here (one line per entry)'),
    ('admin.prompt_kopiert', '{gruppe}: prompt with {n} entries copied{rest}. Paste into the AI, paste the answer below, then “Apply”.'),
    ('admin.angewendet', '{gruppe}: {n} applied (AI suggestion), {dich} for you to review'),
    ('admin.llm_hinweis', '– Copy prompt → paste into the AI → paste answer here → Apply'),
    ('admin.app_fr_code_info', '{art} · {n} codes in all languages. AI = machine-translated.'),
    ('admin.ed_k1', 'Scope (K1)'),
    ('admin.ed_k2', 'Answer type (K2)'),
    ('admin.app_hilfe_intro', 'Six sections – at the bottom on mobile, on the left on a computer. An ⓘ explains each page in one sentence.')
  ) as v(k, w)
 where t.bereich = 'admin' and t.sprache = 'en-GB' and t.schluessel = v.k;

update public.ui_texte t set wert = to_jsonb(v.w), veraltet = false, geaendert = now()
  from (values
    ('admin.llm_hilfe', 'AI pomoć'),
    ('admin.vorschlag_llm', 'Prijedlog AI-ja'),
    ('admin.llm', 'AI'),
    ('admin.llm_antwort_platzhalter', 'Ovdje zalijepi odgovor AI-ja (jedan redak po unosu)'),
    ('admin.prompt_kopiert', '{gruppe}: kopiran prompt s {n} unosa{rest}. Zalijepi u AI, odgovor zalijepi dolje, zatim „Primijeni“.'),
    ('admin.angewendet', '{gruppe}: primijenjeno {n} (prijedlog AI-ja), {dich} tebi za provjeru'),
    ('admin.llm_hinweis', '– kopiraj prompt → zalijepi u AI → ovdje zalijepi odgovor → Primijeni'),
    ('admin.app_ue_tipp', 'Korak 2 nakon dodjele šifre: sadržaj bez teksta na ciljnom jeziku prevodi se u paketima. Admin složi jezično neutralan prompt (izvor: njemački kao master, uz hrvatski i engleski koliko postoje); kopiraš ga u AI i zalijepiš odgovor. Sprema se pod istim šiframa.'),
    ('admin.app_ue_kopiert', 'Prompt kopiran – zalijepi ga u AI.'),
    ('admin.app_ue_schritt2', '2. Odgovor AI-ja'),
    ('admin.app_ue_einfuegen', 'Ovdje zalijepi odgovor AI-ja (jedan redak po šifri, odvojeno tabulatorom)'),
    ('admin.app_bs_mehr', 'Pitanja po jeziku i grupi: Sadržaj › Pitanja · plan igre i generator: Sadržaj › Plan igre.'),
    ('admin.app_fr_code_info', '{art} · šifri na svim jezicima: {n}. AI = strojni prijevod.'),
    ('admin.app_td_tipp', 'Stvara testne igrače koji su vozili u izabranom razdoblju, uz lige prijatelja i duele – da statistike, lige i dueli izgledaju kao u pravom radu. Računa se istom logikom kao u igri. Ponovno stvaranje samo dopunjuje ono što nedostaje. Prije pravog početka sve obrisati.'),
    ('admin.app_td_gemeinsam', 'Lige prijatelja'),
    ('admin.app_td_ligen', 'Lige prijatelja'),
    ('admin.app_td_p_ligen', 'Lige prijatelja …'),
    ('admin.app_bs_hinweis', 'Svi brojevi dolaze iz baze. Nove dane i pakete slaže Sadržaj › Plan igre (i baza noću).'),
    ('admin.ed_k1', 'Važenje (K1)'),
    ('admin.ed_k2', 'Vrsta odgovora (K2)'),
    ('admin.ed_ki_titel', 'AI pomoć'),
    ('admin.ed_ki_info', 'Gumb složi prompt. Kopiraj, zalijepi u AI, odgovor zalijepi dolje, pregledaj i primijeni. Ništa se ne mijenja bez pregleda.'),
    ('admin.ed_ki_antwort', 'Odgovor AI-ja'),
    ('admin.ed_ki_antwort_ph', 'Ovdje zalijepi odgovor AI-ja (jedan redak po stavci)'),
    ('admin.app_hilfe_intro', 'Šest područja – na mobitelu dolje, na računalu lijevo. ⓘ objašnjava svaku stranicu u jednoj rečenici.'),
    ('admin.ui_filter_ki', 'od AI-ja'),
    ('admin.ui_stand', 'prevedeno {fertig} od {gesamt} · zastarjelo {veraltet} · od AI-ja {ki}')
  ) as v(k, w)
 where t.bereich = 'admin' and t.sprache = 'hr-HR' and t.schluessel = v.k;

commit;

-- 72-11: Igrači – „još nema duela“ za račun s otvorenim duelom: admin čita ocjenu tek od prvog ZAVRŠENOG duela, igra pokazuje početnih 1000
begin;
update public.ui_texte set wert = to_jsonb('noch kein beendetes Duell (Start: 1000)'::text), veraltet = false, geaendert = now() where bereich = 'admin' and sprache = 'de-DE' and schluessel = 'admin.app_sp_duell_kein';
update public.ui_texte set wert = to_jsonb('no finished duel yet (starts at 1000)'::text), veraltet = false, geaendert = now() where bereich = 'admin' and sprache = 'en-GB' and schluessel = 'admin.app_sp_duell_kein';
update public.ui_texte set wert = to_jsonb('još nema završenog duela (početak: 1000)'::text), veraltet = false, geaendert = now() where bereich = 'admin' and sprache = 'hr-HR' and schluessel = 'admin.app_sp_duell_kein';
commit;
