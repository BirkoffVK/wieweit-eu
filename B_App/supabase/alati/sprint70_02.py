# Sprint 70-02 (7. 12. 2026): izdanja po ciljnoj skupini, zamjena budućih paketa iz admina, dan na jeziku skupine.
# Funkcije se uzimaju iz 70-01 (Done/) i mijenjaju provjerenim zamjenama (svaka točno jednom).
import os, re
H = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(H, '..', 'migrations', 'Done', '20261207110000_sprint70_01_generator_zielgruppe.sql')
OUT = os.path.join(H, '..', 'migrations', '20261207120000_sprint70_02_izdanja_ersetzen_sprache.sql')
s = open(SRC, encoding='utf-8').read()

def fn(sig):
    m = re.search(r'create or replace function public\.' + re.escape(sig) + r'.*?\n\$\$;\n', s, re.S)
    assert m, sig
    return m.group(0)

def rep(x, a, b):
    assert x.count(a) == 1, (a, x.count(a))
    return x.replace(a, b)

pe = fn('pakete_erzeugen(p_spiel text, p_zielgruppe text')
pe = rep(pe, "  v_kurz boolean;\nbegin\n", "  v_kurz boolean;\n  v_izd text[];\nbegin\n")
pe = rep(pe, "    raise exception 'nepoznata ciljna skupina %', p_zielgruppe;\n  end if;",
             "    raise exception 'nepoznata ciljna skupina %', p_zielgruppe;\n  end if;\n"
             "  select izdanja into v_izd from public.zielgruppen where id = p_zielgruppe;")
pe = rep(pe, "('leicht', 'mittel', 'schwer') and zielgruppe = p_zielgruppe;\n",
             "('leicht', 'mittel', 'schwer') and zielgruppe = p_zielgruppe\n       and (cardinality(v_izd) = 0 or edition = any (v_izd));\n")

te = fn('tag_erstellen(')
te = rep(te, "  v_zg text;\nbegin\n", "  v_zg text;\n  v_sp text;\nbegin\n")
te = rep(te, "  if v_zg is null then return 'keine_zielgruppe'; end if;\n",
             "  if v_zg is null then return 'keine_zielgruppe'; end if;\n"
             "  select sprache into v_sp from public.zielgruppen where id = v_zg;\n")
te = rep(te, "and t.code = a.code and t.sprache = 'de'", "and t.code = a.code and t.sprache = v_sp")
te = rep(te, "and ft.code = f.code and ft.sprache = 'de'", "and ft.code = f.code and ft.sprache = v_sp")

view = re.search(r'create or replace view public\.katalog_fragen_spiel as.*?;\n', s, re.S).group(0)
view = rep(view, "    join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = 'de'\n",
               "    join public.katalog_fragen f0 on f0.edition = a.edition and f0.code = a.frage_code\n"
               "    left join public.zielgruppen z on z.id = f0.zielgruppe\n"
               "    join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = coalesce(z.sprache, 'de')\n")

sql = f"""-- Sprint 70-02 (odluke Kresimira 7. 12. 2026):
--   * zielgruppen.izdanja – iz kojih izdanja ciljna skupina smije slagati pakete (prazno = sva izdanja skupine); de-DE → 02
--   * pakete_erzeugen poštuje izdanja skupine
--   * tag_erstellen čita pitanja i odgovore na jeziku skupine (zielgruppen.sprache), ne više fiksno 'de'
--   * katalog_fragen_spiel: posjećenost za težinu na jeziku skupine pitanja
--   * admin: admin_zielgruppe_stand, admin_zielgruppe_izdanja_setzen, admin_pakete_ersetzen (sve u dnevniku)
begin;

alter table public.zielgruppen add column if not exists izdanja text[] not null default '{{}}';
update public.zielgruppen set izdanja = array['02'] where id = 'de-DE';

{view}
{pe}
{te}
-- stanje za admin: ciljna skupina igre, izdanja s brojem pitanja te skupine, paketi
create or replace function public.admin_zielgruppe_stand(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_zg text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  select zielgruppe into v_zg from public.spiele where id = p_spiel;
  return jsonb_build_object(
    'zielgruppe', v_zg,
    'name', (select name from public.zielgruppen where id = v_zg),
    'izdanja', (select to_jsonb(izdanja) from public.zielgruppen where id = v_zg),
    'pakete', (select count(*) from public.tag_pakete where spiel = p_spiel and zielgruppe = v_zg),
    'genutzt', (select coalesce(max(t.tag), 0) from public.tag_trassen t join public.daily_offers o on o.country = t.spiel and o.game_date = t.datum where t.spiel = p_spiel),
    'verfuegbar', coalesce((
      select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name,
                                          'fragen', (select count(*) from public.katalog_fragen_spiel f where f.edition = e.edition and f.zielgruppe = v_zg))
                       order by e.edition)
        from public.katalog_editionen e), '[]'::jsonb));
end;
$$;

create or replace function public.admin_zielgruppe_izdanja_setzen(p_zielgruppe text, p_izdanja text[])
returns void
language plpgsql security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.zielgruppen set izdanja = coalesce(p_izdanja, '{{}}') where id = p_zielgruppe;
  if not found then raise exception 'nepoznata ciljna skupina %', p_zielgruppe; end if;
  perform public.admin_protokoll_schreiben('zielgruppe_izdanja', null, p_zielgruppe, jsonb_build_object('izdanja', p_izdanja));
end;
$$;

create or replace function public.admin_pakete_ersetzen(p_spiel text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_zg text;
  v_n int;
  v_behalten int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  select zielgruppe into v_zg from public.spiele where id = p_spiel;
  if v_zg is null then raise exception 'igra % nema ciljnu skupinu', p_spiel; end if;
  v_n := public.pakete_ersetzen(p_spiel, v_zg);
  select count(*) - v_n into v_behalten from public.tag_pakete where spiel = p_spiel and zielgruppe = v_zg;
  perform public.admin_protokoll_schreiben('pakete_ersetzt', null, p_spiel, jsonb_build_object('zielgruppe', v_zg, 'neu', v_n, 'behalten', v_behalten));
  return jsonb_build_object('neu', v_n, 'behalten', v_behalten);
end;
$$;

revoke all on function public.admin_zielgruppe_stand(text) from public, anon;
revoke all on function public.admin_zielgruppe_izdanja_setzen(text, text[]) from public, anon;
revoke all on function public.admin_pakete_ersetzen(text) from public, anon;
grant execute on function public.admin_zielgruppe_stand(text) to authenticated;
grant execute on function public.admin_zielgruppe_izdanja_setzen(text, text[]) to authenticated;
grant execute on function public.admin_pakete_ersetzen(text) to authenticated;

commit;
notify pgrst, 'reload schema';
select public.katalog_stufen_aktualisieren() as stufen;
"""
open(OUT, 'w', encoding='utf-8', newline='\n').write(sql)
print(os.path.basename(OUT), len(sql), 'zagrade', sql.count('(') - sql.count(')'))
