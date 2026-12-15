-- 14. 12. 2026 (Kresimir): novi jezici sučelja i sadržaja – azerbajdžanski, armenski, gruzijski (IR Istok i Kavkaz) i ruski
-- („završit će rat u Ukrajini jednom“). Sučelje skriveno u izborniku (im_menue = false) dok tekstovi nisu prevedeni.
insert into public.ui_sprachen (code, basis, spiel, admin, im_menue, geaendert) values
('az-AZ', null, true, false, false, now()), ('hy-AM', null, true, false, false, now()),
('ka-GE', null, true, false, false, now()), ('ru-RU', null, true, false, false, now())
on conflict (code) do nothing;
insert into public.jezici (kod, naziv, ui_sprache, geraet, reihenfolge, lernen) values
($$az$$, $$Azərbaycan dili$$, $$az-AZ$$, array[$$az-AZ$$, $$az$$], 66, false),
($$hy$$, $$Հայերեն$$, $$hy-AM$$, array[$$hy-AM$$, $$hy$$], 67, false),
($$ka$$, $$ქართული$$, $$ka-GE$$, array[$$ka-GE$$, $$ka$$], 68, false),
($$ru$$, $$Русский$$, $$ru-RU$$, array[$$ru-RU$$, $$ru$$], 69, false)
on conflict (kod) do nothing;
