-- Sprint 105-01: riječ „Prototyp“ iz podnožja igre i stranica Workera, svi jezici. IZVESTI TEK KOD OTVARANJA IGRE (odluka Kresimira).
begin;
-- „dabrory.games · Prototyp“ → „dabrory.games“
update public.ui_texte set wert = to_jsonb(split_part(wert #>> '{}', ' · ', 1)), geaendert = now()
 where bereich = 'spiel' and schluessel = 'fuss.ein_spiel_von' and jsonb_typeof(wert) = 'string' and wert #>> '{}' like '% · %';
-- „Ein Spiel von {studio} · Prototyp · {archiv} · {bahnhoefe}“ → bez drugog dijela
update public.ui_texte set wert = to_jsonb(regexp_replace(wert #>> '{}', ' · [^·{}]+ · \{archiv\}', ' · {archiv}')), geaendert = now()
 where bereich = 'spiel' and schluessel = 'worker.fuss' and jsonb_typeof(wert) = 'string' and wert #>> '{}' ~ ' · [^·{}]+ · \{archiv\}';
commit;
