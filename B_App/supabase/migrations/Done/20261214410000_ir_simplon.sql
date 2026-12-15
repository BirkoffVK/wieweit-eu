-- O11 (Kresimir 14. 12. 2026): IR-TR postaje liga Simplon – Turska + zemlje zapadne Europe s velikom turskom dijasporom
-- (Njemačka, Francuska, Nizozemska, Austrija, Belgija; bez Švicarske). Šifra IR-TR ostaje (veze u bazi), naziv Simplon.
-- Jezici: tr osnovni; de, at, fr, nl za drugu i treću generaciju u dijaspori. Stanovnika: ≈ 85 mil. Turska + ≈ 4,7 mil. dijaspora.
update public.ir_regije
   set naziv = '{"de": "Simplon", "en": "Simplon", "hr": "Simplon"}'::jsonb,
       dijelovi = array['TR', 'DE', 'FR', 'NL', 'AT', 'BE'],
       jezici = array['tr', 'de', 'at', 'fr', 'nl'],
       stanovnika = 90
 where sifra = 'IR-TR';
