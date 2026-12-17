-- 16. 12. 2026 (Kresimir: „sve da se zove ed_03 i da tu ne bude više taj cirkus“): sav sadržaj Vožnje na izdanju ed_03.
-- Katalog ed_02 su tri odvojena seta (šifre se ne preklapaju ni među razinama ni s ed_03): zajednička 152 (KO) u 49 izvora,
-- 12 IR izvora (ir:IR-…) i ostatak nacionalnih (nac:XX). Ništa se ne prepisuje ni ne prevodi – mijenja se samo oznaka izdanja;
-- odobrenje (freigabe) i status pitanja ostaju. Duel i Skretnica se ne diraju (ne ovise o izdanjima kataloga).
-- katalog_fragen.edition → ON UPDATE CASCADE na katalog_fragen_text, katalog_antworten (→ katalog_antworten_text), katalog_objave;
-- kat_id je izveden stupac (kat_<izvor>_e03_…) i mijenja se sam. Okidači kataloga su samo za INSERT.
-- Izvodi se izvor po izvor (≈ 4,6 mil. redaka; de-CH ≈ 13 s), svaki u svojoj transakciji; na kraju završni dio.
-- Prije: 20261216100000_ed03_a_brisanje_igara.sql (igre, paketi i dani ed_02 obrisani).

-- 1. dio: izvor po izvor
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'az-AZ'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'bg-BG'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'bs-BA'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'cs-CZ'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'da-DK'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'de-AT'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'de-CH'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'de-DACH'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'de-DE'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'el-GR'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'en-AU'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'en-BRIT'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'en-CA'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'en-GB'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'en-US'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'es-AR'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'es-CL'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'es-CO'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'es-ES'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'es-IBER'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'es-MX'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'es-PE'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'es-VE'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'et-EE'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'fi-FI'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'fr-BE'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'fr-FR'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'fr-FRMC'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'ga-IE'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'hr-EXYU'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'hr-HR'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'hu-HU'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'hy-AM'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'is-IS'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'it-APEN'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'it-IT'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'ka-GE'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'lt-LT'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'lv-LV'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'mk-MK'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'mt-MT'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'nb-NO'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'nl-BENELUX'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'nl-NL'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'pl-PL'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'pl-V4'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'pt-BR'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'pt-PT'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'ro-JIE'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'ro-RO'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'ru-RU'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'sk-SK'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'sl-SI'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'sq-XK'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'sr-RS'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'sv-NORD'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'sv-SE'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'tr-SIMPLON'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'tr-TR'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'uk-ISTOK'; commit;
begin; update public.katalog_fragen set edition = '03' where edition = '02' and zielgruppe = 'uk-UA'; commit;

-- 2. dio: završno
begin;
-- nazivi grupa (postoje samo za ed_02)
update public.katalog_gruppen set edition = '03' where edition = '02';
-- statusi „Izdanje gotovo“ ed_02 se ne prenose – status ed_03 postavlja se u čarobnjaku nakon odobrenja
delete from public.katalog_izdanje_status where edition = '02';
-- pravilo moderacije s kat_id iz ed_02
update public.answer_rules set question_id = regexp_replace(question_id, '_e02_', '_e03_') where question_id like 'kat\_%\_e02\_%';
do $$
begin
  if exists (select 1 from public.katalog_fragen where edition = '02') then
    raise exception 'ed_02: u katalogu još ima pitanja – izdanje se ne briše';
  end if;
end $$;
-- izdanje ed_02 iz popisa (prazno; FK katalog_fragen / katalog_gruppen bi inače kaskadno brisao)
delete from public.katalog_editionen where edition = '02';
-- razine pitanja (katalog_stufen) iznova iz pogleda katalog_fragen_spiel
select public.katalog_stufen_aktualisieren();
commit;
