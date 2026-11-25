-- Sprint 28 (C5, odluka Kresimira 24. 11. 2026): usporedba nakon vožnje (histogram „Im Vergleich“) već od 10 službenih vožnji dana.
-- Javne stranice dana i kolodvora i dalje koriste min_tag (20) – mijenja se samo prag u igri (novi ključ min_vergleich).
-- Ostale vrijednosti reisen_konst ostaju kao u 20261122100000_sprint16_bahnhof.sql.

create or replace function public.reisen_konst()
returns jsonb
language sql
immutable
set search_path = ''
as $$ select '{"min_tag": 20, "min_vergleich": 10, "min_zelle": 5, "min_spieler": 3, "min_prozent": 50, "top": 3, "bin": 5}'::jsonb $$;

create or replace function public.tagesstand(p_offer bigint, p_hin numeric, p_hin_radar boolean, p_rueck numeric, p_rueck_radar boolean)
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_min integer := coalesce((public.reisen_konst() ->> 'min_vergleich')::int, (public.reisen_konst() ->> 'min_tag')::int);
  v_n integer := public.reisen_fahrten(p_offer);
  v_h jsonb;
  v_r jsonb;
begin
  if v_n >= v_min then
    v_h := public.reisen_histogramm(p_offer, 'hin') || public.reisen_vergleich(p_offer, 'hin', p_hin, p_hin_radar);
    v_r := public.reisen_histogramm(p_offer, 'rueck');
    if (v_r ->> 'n')::int >= v_min then
      v_r := v_r || public.reisen_vergleich(p_offer, 'rueck', p_rueck, p_rueck_radar);
    else
      v_r := jsonb_build_object('n', (v_r ->> 'n')::int);
    end if;
  end if;
  return jsonb_build_object('fahrten', v_n, 'min', v_min, 'hin', v_h, 'rueck', v_r, 'stand', now());
end;
$$;
