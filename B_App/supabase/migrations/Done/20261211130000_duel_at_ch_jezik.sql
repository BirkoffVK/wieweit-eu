-- Duel de-AT / de-CH (Kresimir 11. 12. 2026): stara greška iz upisa varijanti (9. 12.) – pitanja i tekstovi upisani s jezikom 'de'
-- umjesto jezika skupine ('at', 'ch'), kao u Vožnji. Admin Izdanja zato javlja „otvoreno pitanja“. Samo prepis oznake jezika.
set statement_timeout = '15min';

update public.duell_texte t set sprache = 'at'
  from public.duell_fragen f
 where f.zielgruppe = 'de-AT' and t.code = f.id and t.sprache = 'de';
update public.duell_texte t set sprache = 'at'
  from public.duell_optionen o join public.duell_fragen f on f.id = o.frage_id
 where f.zielgruppe = 'de-AT' and t.code = o.code and t.sprache = 'de';

update public.duell_texte t set sprache = 'ch'
  from public.duell_fragen f
 where f.zielgruppe = 'de-CH' and t.code = f.id and t.sprache = 'de';
update public.duell_texte t set sprache = 'ch'
  from public.duell_optionen o join public.duell_fragen f on f.id = o.frage_id
 where f.zielgruppe = 'de-CH' and t.code = o.code and t.sprache = 'de';

update public.duell_fragen set sprache = 'at' where zielgruppe = 'de-AT' and sprache = 'de';
update public.duell_fragen set sprache = 'ch' where zielgruppe = 'de-CH' and sprache = 'de';
