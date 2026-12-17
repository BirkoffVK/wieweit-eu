-- 16. 12. 2026 (Kresimir): IR-EXYU dobiva znak – plava-bijela-crvena (vodoravno) bez petokrake (Storage znakovi/ir-exyu-zastava.webp),
-- umjesto zastave jezika igre (hr → 🇭🇷). Blender znak ir-exyu.webp ostaje u spremniku.
begin;
update public.igre set znak = 'ir-exyu-zastava' where karta = 'IR-EXYU';
commit;
