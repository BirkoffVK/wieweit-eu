-- Sprint 57-04 (9. 12. 2026): duljine veza hr / gb iznova iz koordinata s Wikidate (zračna udaljenost, kao tools/netz.py).
begin;
update public.netz_kanten k
   set km = round((2 * 6371 * asin(sqrt(power(sin(radians(b.lat - a.lat) / 2), 2)
                                       + cos(radians(a.lat)) * cos(radians(b.lat)) * power(sin(radians(b.lon - a.lon) / 2), 2))))::numeric)
  from public.netz_orte a, public.netz_orte b
 where k.spiel in ('hr', 'gb') and a.spiel = k.spiel and a.id = k.a and b.spiel = k.spiel and b.id = k.b;
commit;
