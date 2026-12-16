import json
F=json.load(open('_tmp/s91/f3.json',encoding='utf-8'))
def zamijeni(ime, parovi):
    s=F[ime]
    for a,b in parovi:
        assert a in s,(ime,a); s=s.replace(a,b,1)
    return s.rstrip()+';\n'
out=["-- 91-05 (Sprint 91, nakon deploya 15. 12. 2026): traženje protivnika uklonjeno iz baze – duell_suchen, duell_bestaetigen,",
     "-- duell_suche_beenden, fs_reservierung_nutzen, fs_suche_neu i tablica duell_suche; funkcije koje su ih zvale bez tih redaka.",
     "-- rezervirani Fahrscheini aktivnih traženja vraćaju se igračima",
     "select public.fahrschein_buchung_rueck(fahrschein_buchung) from public.duell_suche where fahrschein_buchung is not null;",""]
out.append(zamijeni('fahrschein_rueck',[("""    update public.duell_suche set fahrschein_buchung = b.id
     where user_id = b.user_id and fahrschein_buchung is null;
    if found then
      update public.fahrschein_buchungen set duell_id = null where id = b.id;
    else
      perform public.fahrschein_buchung_rueck(b.id);
    end if;""","""    perform public.fahrschein_buchung_rueck(b.id);   -- 91-05: bez rezervacije traženja""")]))
out.append(zamijeni('fs_duell_neu',[("""  if new.art = 'zufall' then
    if not public.fs_reservierung_nutzen(new.spieler_a, new.id) then
      perform public.fahrschein_abbuchen(new.spieler_a, new.id, false);   -- samo traženja starija od ove dopune
    end if;
  else
    perform public.fahrschein_abbuchen(new.spieler_a, new.id, true);
  end if;""","""  perform public.fahrschein_abbuchen(new.spieler_a, new.id, true);   -- 91-05: nema više nasumičnog para (zufall) s rezervacijom""")]))
out.append(zamijeni('duell_ablauf',[("""  -- par otpao (odbijen / istekao) → traži dalje; par je već krenuo i završio → redak traženja je star, briše se
  delete from public.duell_suche s
   where angebot is not null and exists (select 1 from public.duelle d where d.id = s.angebot and d.status not in ('angebot', 'laeuft', 'abgebrochen'));
  update public.duell_suche s set angebot = null
   where angebot is not null and not exists (select 1 from public.duelle d where d.id = s.angebot and d.status in ('angebot', 'laeuft'));
  delete from public.duell_suche where zuletzt_da < now() - interval '2 minutes';
""","")]))
out.append(zamijeni('duell_offen_erstellen',[("  perform public.duell_suche_beenden();\n","")]))
out.append(zamijeni('duell_link_erstellen',[("  perform public.duell_suche_beenden();\n","")]))
out.append(zamijeni('duell_merge',[("  delete from public.duell_suche where user_id = p_alt;\n","")]))
out.append(zamijeni('admin_igra_loeschen',[("  delete from public.duell_suche where spiel = p_igra;\n","")]))
out.append(zamijeni('meine_duelle',[("    'suche', exists (select 1 from public.duell_suche where user_id = v_uid),","    'suche', false,   -- 91-05: traženja više nema")]))
out.append("""drop function if exists public.duell_suchen();
drop function if exists public.duell_bestaetigen(uuid, boolean);
drop function if exists public.duell_suche_beenden();
drop function if exists public.fs_reservierung_nutzen(uuid, uuid);
drop table if exists public.duell_suche;
drop function if exists public.fs_suche_neu();
""")
open('supabase/migrations/20261215160000_91_05_bez_trazenja.sql','w',encoding='utf-8').write('\n'.join(out))
print('ok')
