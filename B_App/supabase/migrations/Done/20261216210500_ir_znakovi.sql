-- 16. 12. 2026 (Kresimir): Interrail lige imaju svoje znakove (Blender, Storage znakovi/ir-*.webp), zastave ostaju nacionalni simboli.
-- Znak uz regiju (ir_regije.znak); igra IR regije bez vlastitog znaka dobiva ga pri upisu (okidač) – i igre koje se tek naprave.
-- IR-EXYU: umjesto trobojnice (ir-exyu-zastava, 20261216204500) Blender znak ir-exyu. IR-V4 još nema sliku (bez znaka = zastava jezika).
begin;

alter table public.ir_regije add column if not exists znak text;
comment on column public.ir_regije.znak is '16. 12. 2026: znak IR lige (Storage znakovi/<znak>.webp) – prenosi se na igre regije (okidač igre_ir_znak)';

update public.ir_regije r set znak = v.znak
  from (values ('IR-DACH', 'ir-dach'), ('IR-BENELUX', 'ir-benelux'), ('IR-BRIT', 'ir-brit'), ('IR-FR', 'ir-frmc'), ('IR-IBER', 'ir-iber'),
               ('IR-APEN', 'ir-apen'), ('IR-NORD', 'ir-nord'), ('IR-EXYU', 'ir-exyu'), ('IR-JIE', 'ir-jie'), ('IR-ISTOK', 'ir-istok'),
               ('IR-TR', 'ir-simplon')) v (sifra, znak)
 where r.sifra = v.sifra;

create or replace function public.igre_ir_znak()
returns trigger
language plpgsql set search_path = '' as $$
begin
  if new.razina = 'ir' and new.znak is null then
    new.znak := (select r.znak from public.ir_regije r where r.sifra = new.karta);
  end if;
  return new;
end;
$$;
drop trigger if exists igre_ir_znak on public.igre;
create trigger igre_ir_znak before insert or update of karta, razina, znak on public.igre
  for each row execute function public.igre_ir_znak();

update public.igre i set znak = r.znak
  from public.ir_regije r
 where i.razina = 'ir' and r.sifra = i.karta and r.znak is not null and i.znak is distinct from r.znak;

commit;
