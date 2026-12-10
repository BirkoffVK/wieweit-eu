-- 78-00j: tekstovi admina za učitavanje slika Erfolga i vozila
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.bild_hochladen', 'de-DE', 'admin', to_jsonb('Bild hochladen'::text), 'quelle'),
('admin.bild_keins', 'de-DE', 'admin', to_jsonb('kein Bild (Emoji)'::text), 'quelle'),
('admin.bild_nur_webp', 'de-DE', 'admin', to_jsonb('Nur WebP-Bilder'::text), 'quelle'),
('admin.bild_gross', 'de-DE', 'admin', to_jsonb('Bild zu groß (max. 512 KB)'::text), 'quelle'),
('admin.bild_hochladen', 'en-GB', 'admin', to_jsonb('Upload image'::text), 'import'),
('admin.bild_keins', 'en-GB', 'admin', to_jsonb('no image (emoji)'::text), 'import'),
('admin.bild_nur_webp', 'en-GB', 'admin', to_jsonb('WebP images only'::text), 'import'),
('admin.bild_gross', 'en-GB', 'admin', to_jsonb('Image too large (max. 512 KB)'::text), 'import'),
('admin.bild_hochladen', 'hr-HR', 'admin', to_jsonb('Učitaj sliku'::text), 'import'),
('admin.bild_keins', 'hr-HR', 'admin', to_jsonb('nema slike (emoji)'::text), 'import'),
('admin.bild_nur_webp', 'hr-HR', 'admin', to_jsonb('Samo WebP slike'::text), 'import'),
('admin.bild_gross', 'hr-HR', 'admin', to_jsonb('Slika je prevelika (najviše 512 KB)'::text), 'import')
on conflict do nothing;
