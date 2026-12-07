-- Katalog: freigabe za sva pitanja bez nje (Kresimir 6. 12. 2026: „uključit ćemo i to – SQL koji sve stavlja freigabe“).
-- Stanje prije: 1.265 pitanja u igri (bereit + freigabe); bez freigabe 400, sva sa statusom Kataloga „Spremno“ i s njemačkim odgovorima:
--   ed 01 bereit 338 (prvi uvoz) + 38 (prolaz p1) · ed 02 pruefen 23 (S54 nadopuna) · ed 01 entwurf 1
-- Sada: status = bereit, freigabe = true → od sljedećeg paketa dana (tag_pakete) i ta pitanja ulaze u igru. Ukupno 1.665 pitanja u igri.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

update public.katalog_fragen
   set status = 'bereit', freigabe = true, version = version + 1, geaendert = now()
 where aktiv and (not freigabe or status <> 'bereit');

-- provjera (očekivano: 1665 | 1665):
select count(*) filter (where status = 'bereit' and freigabe and aktiv) as u_igri, count(*) as ukupno from public.katalog_fragen;
