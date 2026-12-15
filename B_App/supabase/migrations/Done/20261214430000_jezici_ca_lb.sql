-- 14. 12. 2026 (Kresimir): katalonski i luksemburški – jezici sučelja i sadržaja (IR Iberija, IR Benelux, karte).
-- Sučelje skriveno dok tekstovi nisu prevedeni.
insert into public.ui_sprachen (code, basis, spiel, admin, im_menue, geaendert) values
('ca-ES', null, true, false, false, now()), ('lb-LU', null, true, false, false, now())
on conflict (code) do nothing;
insert into public.jezici (kod, naziv, ui_sprache, geraet, reihenfolge, lernen) values
($$ca$$, $$Català$$, $$ca-ES$$, array[$$ca-ES$$, $$ca-AD$$, $$ca$$], 70, false),
($$lb$$, $$Lëtzebuergesch$$, $$lb-LU$$, array[$$lb-LU$$, $$lb$$], 71, false)
on conflict (kod) do nothing;
