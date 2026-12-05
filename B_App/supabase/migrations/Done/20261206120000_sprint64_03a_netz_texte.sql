-- Sprint 64-03a (Supabase = jedini izvor istine): tekstovi gradova (pozdrav + rečenica u oblačiću) iz content/routen/texte_de.yaml u bazu.
--   netz_texte                         – po kolodvoru i jeziku (de = izvor, Master 0; ostali jezici = prijevod, 64-03b kroz Übersetzung)
--   spiel_daten_lesen()                – dopunjeno: 'texte' { "<igra>": { "<kolodvor>": { gruss, text } } } na jeziku igre (build igre, Worker preko builda)
--   admin_netz(p_spiel)                – dopunjeno: 'texte' (svi jezici) za stranicu Netz
--   admin_netz_text_speichern(...)     – admin Inhalte › Netz: pozdrav i tekst kolodvora po jeziku (provjera + dnevnik; prazno = briše)
-- Punjenje: 81 tekstova za kolodvore mreže glavne igre (ostala mjesta iz datoteke – bivše Regio lige – ostaju u arhivi).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno – postojeći tekstovi se ne prepisuju).

create table if not exists public.netz_texte (
  spiel    text not null,
  ort      text not null,
  sprache  text not null check (sprache ~ '^[a-z]{2}$'),
  gruss    text not null default '',
  text     text not null default '',
  qa       text not null default 'mensch',          -- mensch | ki (prijevod KI-jem, 64-03b)
  geaendert timestamptz not null default now(),
  primary key (spiel, ort, sprache),
  foreign key (spiel, ort) references public.netz_orte (spiel, id) on delete cascade
);
alter table public.netz_texte enable row level security;
revoke all on table public.netz_texte from public, anon, authenticated;
grant select, insert, update, delete on public.netz_texte to service_role;
comment on table public.netz_texte is '64-03a: pozdrav i tekst po kolodvoru i jeziku (oblačić u vožnji, stranice kolodvora) – uređuje admin Inhalte › Netz';

insert into public.netz_texte (spiel, ort, sprache, gruss, text)
select 'de', v.ort, 'de', v.gruss, v.text
from (values
  ('muenchen', 'Servus!', 'Weltstadt mit Herz! Weißwurst nur vor dem Zwölfuhrläuten, die Maß nur im Krug – und „Grüß Gott“ statt „Hallo“.'),
  ('nuernberg', 'Grüß Gott!', 'Drei im Weggla! Die Rostbratwürste sind angeblich so klein, damit man sie nachts durchs Schlüsselloch reichen konnte.'),
  ('augsburg', 'Servus!', 'In der Fuggerei, der ältesten bestehenden Sozialsiedlung der Welt, kostet die Jahresmiete seit Jahrhunderten 0,88 Euro – plus drei Gebete am Tag.'),
  ('regensburg', 'Servus!', 'Steinerne Brücke und die Wurstkuchl, die seit Jahrhunderten Bratwürste auf Kraut serviert. An Hunger ist hier noch keiner gestorben.'),
  ('wuerzburg', 'Servus!', 'Frankenwein im Bocksbeutel, der Flasche mit Bauch – und eine Residenz, so prunkvoll, dass selbst Napoleon gestaunt haben soll.'),
  ('ingolstadt', 'Servus!', 'Audi-Stadt, Geburtsort des Reinheitsgebots von 1516 – und laut Roman hat Victor Frankenstein hier studiert. Gruselig gut.'),
  ('bamberg', 'Servus!', 'Rauchbier! Schmeckt nach Schinken, sagen die einen. Nach Lagerfeuer, sagen die anderen. Die Bamberger sagen: schmeckt.'),
  ('bayreuth', 'Servus!', 'Auf Karten für die Wagner-Festspiele wartet man hier gern ein paar Jahre. Du bist heute schneller durch.'),
  ('passau', 'Servus!', 'Dreiflüssestadt: Donau, Inn und Ilz treffen sich hier – manchmal auch unangemeldet im Erdgeschoss.'),
  ('bad_fuessing', 'Servus!', 'Einer der übernachtungsstärksten Kurorte Europas. Erst noch ins Thermalwasser – oder gleich Gas geben?'),
  ('berchtesgaden', 'Grüß Gott!', 'Am Königssee bläst der Bootsführer die Trompete, und die Felswand antwortet. Darüber thront der Watzmann – samt Frau und Kindern.'),
  ('garmisch', 'Grüß Gott!', 'Zugspitze, 2.962 Meter. Höher geht''s in Deutschland nicht – also schnauf kurz durch und genieß die Aussicht.'),
  ('fuessen', 'Grüß Gott!', 'Gleich ums Eck steht Neuschwanstein, das Märchenschloss von Ludwig II. – angeblich Vorbild für ein berühmtes Märchenschloss in Amerika.'),
  ('lindau', 'Servus!', 'Löwe und Leuchtturm bewachen die Hafeneinfahrt, der Bodensee glitzert, und drüben winken Österreich und die Schweiz.'),
  ('stuttgart', 'Grüß Gott!', 'Schaffe, schaffe, Häusle baue – und die Kehrwoche nicht vergessen! Daimler und Porsche vor der Tür, Maultaschen auf dem Teller.'),
  ('mannheim', 'Hallo!', 'Quadratestadt mit Adressen wie „Q6, 1“ oder „P7“. Hier rollte Drais 1817 mit der Laufmaschine los – und Bertha Benz 1888 mit dem ersten Auto zur Mutter nach Pforzheim.'),
  ('karlsruhe', 'Hallo!', 'Fächerstadt: Alle Straßen laufen strahlenförmig aufs Schloss zu. Und weil hier das Bundesverfassungsgericht sitzt, hat Karlsruhe oft das letzte Wort.'),
  ('freiburg', 'Salli!', 'Wer aus Versehen in ein Bächle tritt, heiratet angeblich einen Freiburger. Sonnigste Stadt Deutschlands, sagt man hier – und meistens stimmt''s.'),
  ('heidelberg', 'Hallo!', 'Viele haben hier ihr Herz verloren – du verlierst hoffentlich nur ein paar Minuten am Schloss.'),
  ('heilbronn', 'Grüß Gott!', 'Heimat vom Käthchen und vom Trollinger. Den Wein trinkt man hier aus dem Viertele, nicht aus dem Glas.'),
  ('ulm', 'Grüß Gott!', 'Höchster Kirchturm der Welt, 161,5 Meter. Der Schneider von Ulm wollte von hier fliegen und landete in der Donau – du fliegst hoffentlich besser.'),
  ('tuebingen', 'Grüß Gott!', 'Stocherkähne auf dem Neckar, Hölderlin im Turm und eine Altstadt, in der fast jeder Dritte studiert.'),
  ('konstanz', 'Grüß Gott!', 'Am Hafen dreht sich die Imperia, eine üppige Betondame mit Kaiser und Papst in den Händen – Erinnerung ans Konzil von 1414 bis 1418.'),
  ('goeppingen', 'Grüß Gott!', 'Unterm Hohenstaufen wurde Märklin groß, und in der Halle fliegen die Handbälle: Frisch Auf!'),
  ('baden_baden', 'Hallo!', 'So schön, dass man''s zweimal sagt. Kurhaus, Casino, Caracalla-Therme – hier hat schon Dostojewski sein Glück am Roulettetisch versucht.'),
  ('koeln', 'Alaaf!', 'Der Köbes stellt dir so lange Kölsch hin, bis du den Deckel drauflegst. Et hätt noch immer jot jejange.'),
  ('duesseldorf', 'Helau!', 'Altbier statt Kölsch – und wehe, du bestellst hier ein Kölsch! Kö, Kunst und die längste Theke der Welt.'),
  ('dortmund', 'Glück auf!', 'Borussia, Bier und Bergbau. Allein die Südtribüne hat mehr Leute als manche Kleinstadt.'),
  ('essen', 'Glück auf!', 'Früher Kohle, heute Welterbe Zeche Zollverein. Hömma, so grün hattest du dir den Pott nicht vorgestellt, wa?'),
  ('bonn', 'Tach!', 'Beethovens Geburtsstadt und bis 1990 Hauptstadt – heute „Bundesstadt“. Und die Gummibärchen wurden auch hier erfunden.'),
  ('bielefeld', 'Hallo?', 'Bielefeld? Gibt''s doch gar nicht! Komisch, du bist gerade trotzdem durchgefahren.'),
  ('muenster', 'Moin!', 'Mehr Fahrräder als Einwohner. Entweder es regnet, oder die Glocken läuten – wenn beides passiert, ist Sonntag.'),
  ('aachen', 'Hallo!', 'Printen, Kaiserdom und Öcher Platt, das selbst Kölner nicht verstehen. Drei Länder schafft man hier in einer Kaffeepause.'),
  ('paderborn', 'Hallo!', 'Am Dom hängt das Dreihasenfenster: drei Hasen, aber zusammen nur drei Ohren. Rechne lieber nicht nach, fahr weiter.'),
  ('siegen', 'Glück auf!', 'Eisenerz und Bergbau haben das Siegerland geprägt. Der Maler Rubens wurde hier geboren – auch wenn Antwerpen das gern vergisst.'),
  ('hannover', 'Hallo!', 'Hier spricht man das reinste Hochdeutsch – sagen die Hannoveraner. Zur Lüttje Lage gehören Bier und Korn gleichzeitig, ohne Kleckern.'),
  ('braunschweig', 'Moin!', 'Heinrich der Löwe hat hier vor über 800 Jahren seinen Bronzelöwen aufgestellt. Der guckt bis heute grimmig.'),
  ('oldenburg', 'Moin!', 'Grünkohl mit Pinkel ist hier fast Religion. Wer auf der Kohlfahrt am meisten verdrückt, wird Kohlkönig.'),
  ('osnabrueck', 'Moin!', 'Friedensstadt: 1648 wurde hier am Westfälischen Frieden mitgeschrieben. Heute streitet man nur noch über Parkplätze.'),
  ('goettingen', 'Moin!', 'Mehr Nobelpreise als freie Parkplätze. Das Gänseliesel gilt als meistgeküsstes Mädchen der Welt – von frisch gebackenen Doktoren.'),
  ('lueneburg', 'Moin!', 'Salz, Heide und Kneipen ohne Ende am Stintmarkt. Für „Rote Rosen“-Fans ist das hier ein Wallfahrtsort.'),
  ('emden', 'Moin!', 'Otto Waalkes stammt von hier, und im Hafen rollen Tausende Autos aufs Schiff. Ostfriesentee mit Kluntje und Sahne – bloß nicht umrühren!'),
  ('goslar', 'Hallo!', 'Kaiserpfalz und Erzbergwerk Rammelsberg: Über tausend Jahre Bergbau haben die Altstadt reich gemacht – heute ist alles Welterbe.'),
  ('frankfurt', 'Ei gude, wie?', 'Mainhattan! Äppelwoi aus dem Bembel, Grie Soß auf dem Teller – und der Banker neben dir babbelt auch Hessisch.'),
  ('wiesbaden', 'Ei gude!', 'Landeshauptstadt mit 26 heißen Quellen. Die Nerobergbahn zieht sich seit 1888 mit Wasserballast den Berg hinauf.'),
  ('kassel', 'Ei gude!', 'Documenta-Stadt: Hier weiß man nie genau, ob das Kunst ist oder eine Baustelle. Oben auf dem Berg schaut Herkules zu.'),
  ('marburg', 'Ei gude!', 'Andere Städte haben eine Uni – in Marburg hat die Uni eine Stadt. Und Treppen, sehr viele Treppen.'),
  ('fulda', 'Ei gude!', 'Bonifatius ruht im Dom, und auf der Wasserkuppe nebenan wurde das Segelfliegen groß. Barock, Bischofssitz und viel Ruhe.'),
  ('leipzig', 'Nu, grüß dich!', 'Messestadt, Bachstadt, Heldenstadt – 1989 fing hier mit den Montagsdemos vieles an. Und Leipziger Allerlei gibt''s obendrauf.'),
  ('dresden', 'Nu, grüß dich!', 'Elbflorenz! Frauenkirche, Zwinger, Semperoper – und ein Sächsisch, das so gemütlich klingt wie ein Sofa.'),
  ('chemnitz', 'Glück auf!', 'Der „Nischel“, ein 40-Tonnen-Kopf von Karl Marx, schaut mitten in der Stadt grimmig drein. 2025 war Chemnitz Kulturhauptstadt Europas.'),
  ('zwickau', 'Glück auf!', 'Hier entstanden der Trabi und die ersten Audis, und Robert Schumann kam hier zur Welt. Heute rollen Elektroautos vom Band.'),
  ('goerlitz', 'Nu, grüß dich!', 'Östlichste Stadt Deutschlands und Hollywoods Lieblingskulisse – „Görliwood“. Über die Brücke spazierst du in fünf Minuten nach Polen.'),
  ('mainz', 'Gude!', 'Gutenberg druckte hier die Bibel, und an Fastnacht ruft ganz Mainz „Helau!“. Den Rest des Jahres gilt: Weck, Worscht un Woi.'),
  ('koblenz', 'Hallo!', 'Am Deutschen Eck fließt die Mosel in den Rhein, Kaiser Wilhelm sitzt hoch zu Ross – und zur Festung Ehrenbreitstein schwebt die Seilbahn.'),
  ('trier', 'Moien!', 'Gilt als älteste Stadt Deutschlands: Die Römer bauten die Porta Nigra, später kam hier Karl Marx zur Welt. Moselwein gibt''s seit fast 2.000 Jahren dazu.'),
  ('kaiserslautern', 'Hallo!', 'Auf dem Betzenberg feiern die Pfälzer ihren FCK. Fritz Walter, Weltmeister von 1954, ist hier bis heute ein Held.'),
  ('kiel', 'Moin moin!', 'Segeln ist hier fast Schulfach. Die Kieler Woche dauert übrigens neun Tage – im Norden rechnet man großzügig.'),
  ('luebeck', 'Moin!', 'Holstentor, Marzipan und sieben Kirchtürme. Thomas Mann hat hier die „Buddenbrooks“ spielen lassen – das Marzipan hat er hoffentlich probiert.'),
  ('flensburg', 'Moin!', 'Hier landen deine Punkte – aber nur die vom Kraftfahrt-Bundesamt. Dazu ein Flens mit Plopp.'),
  ('sylt', 'Moin!', 'Champagner im Strandkorb, Fischbrötchen zum Inselpreis und Wind, der dir gratis eine neue Frisur macht.'),
  ('rostock', 'Moin!', 'Hanse, Hafen und Warnemünde, wo die Kreuzfahrtschiffe vorbeiziehen. Die Uni wurde 1419 gegründet – eine der ältesten Nordeuropas.'),
  ('schwerin', 'Moin!', 'Das Märchenschloss auf der Insel ist Sitz des Landtags. Und der Schlossgeist Petermännchen soll bis heute durch die Gänge spuken.'),
  ('neubrandenburg', 'Moin!', 'Stadt der vier Tore: Backsteingotik rundherum, und dahinter Seen, so weit das Auge reicht.'),
  ('ruegen', 'Moin!', 'Kreidefelsen, Seebrücken und Störtebeker. Caspar David Friedrich hat die Klippen gemalt – du hast leider keine Zeit zum Pinseln.'),
  ('potsdam', 'Hallo!', 'Sanssouci – ohne Sorge. Auf dem Grab des Alten Fritz liegen Kartoffeln, weil er sie in Preußen durchgesetzt hat.'),
  ('cottbus', 'Hallo!', 'Spreewaldgurken in Reichweite und zweisprachige Ortsschilder: Cottbus heißt auf Sorbisch Chóśebuz.'),
  ('frankfurt_oder', 'Hallo!', 'Das andere Frankfurt – Heimat von Heinrich von Kleist. Über die Oderbrücke spazierst du in ein paar Minuten nach Słubice in Polen.'),
  ('neuruppin', 'Hallo!', 'Fontanestadt: Theodor Fontane wurde hier geboren und wanderte später schreibend durch die ganze Mark Brandenburg. Der Ruppiner See liegt vor der Tür.'),
  ('magdeburg', 'Hallo!', 'Otto von Guericke ließ hier Pferde an zwei Halbkugeln ziehen – und das Vakuum hat gewonnen. Willkommen in der Ottostadt.'),
  ('halle', 'Hallo!', 'Händels Geburtsstadt und Heimat der Halloren-Kugeln aus der ältesten Schokoladenfabrik Deutschlands.'),
  ('wittenberg', 'Hallo!', 'Hier soll Luther 1517 seine 95 Thesen an die Kirchentür geschlagen haben. Ob mit Hammer, streiten Historiker bis heute.'),
  ('wernigerode', 'Hallo!', 'Bunte Fachwerkstadt am Harz. Von hier dampft die Brockenbahn hinauf – dorthin, wo in der Walpurgisnacht die Hexen tanzen.'),
  ('erfurt', 'Hallo!', 'Thüringer Rostbratwurst ohne Senf gilt hier als Majestätsbeleidigung. Hoch zum Dom geht''s über die berühmten Domstufen.'),
  ('jena', 'Hallo!', 'Zeiss und Schott haben hier die Optik groß gemacht. Kein Wunder, dass man in Jena den Durchblick hat.'),
  ('eisenach', 'Hallo!', 'Auf der Wartburg übersetzte Luther das Neue Testament, Bach kam hier zur Welt – und bis 1991 baute man in Eisenach den Wartburg. Das Auto, nicht die Burg.'),
  ('berlin', 'Wa?', 'Currywurst, Späti und ein Flughafen, der nur ein paar Jährchen später fertig wurde. Berlin, Berlin, du fährst durch Berlin!'),
  ('hamburg', 'Hummel, Hummel!', '„Moin moin“ gilt hier schon als Geschwätz. Fischbrötchen um fünf Uhr früh auf dem Fischmarkt? Völlig normal.'),
  ('bremen', 'Moin!', 'Esel, Hund, Katze und Hahn wollten nach Bremen – angekommen sind sie im Märchen nie. Du schon.'),
  ('bremerhaven', 'Moin!', 'Von hier wanderten Millionen Menschen nach Amerika aus – das Auswandererhaus erzählt davon. Danach gibt''s Fisch im Fischereihafen.'),
  ('saarbruecken', 'Salü!', 'Grenzstadt mit französischem Charme. Die Lyoner gehört aufs Brötchen – und gegrillt wird natürlich auf dem Schwenker.')
) as v (ort, gruss, text)
where exists (select 1 from public.netz_orte o where o.spiel = 'de' and o.id = v.ort)
on conflict (spiel, ort, sprache) do nothing;

create or replace function public.spiel_daten_lesen()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'domain', coalesce((select s.domain from public.spiele s where s.art = 'haupt' order by s.reihenfolge, s.id limit 1), 'wieweit.com'),
    'spiele', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
                'id', s.id, 'name', s.name, 'kurz', coalesce(s.kurz, s.name), 'art', s.art, 'pfad', s.pfad, 'einstieg', s.einstieg,
                'start', coalesce(s.start, date '2026-11-01'), 'sprache', s.sprache, 'zeitzone', s.zeitzone, 'trasse', s.trasse))
              order by s.reihenfolge, s.id)
              from public.spiele s where s.art = 'haupt' and s.aktiv), '[]'::jsonb),
    'netz', coalesce((select jsonb_object_agg(s.id, jsonb_build_object(
                'orte', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon,
                                    'land', o.land, 'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia)) order by o.reihenfolge nulls last, o.id)
                                  from public.netz_orte o where o.spiel = s.id and o.aktiv), '[]'::jsonb),
                'kanten', coalesce((select jsonb_agg(jsonb_build_array(k.a, k.b, k.km) order by k.a, k.b)
                                    from public.netz_kanten k
                                    join public.netz_orte oa on oa.spiel = k.spiel and oa.id = k.a and oa.aktiv
                                    join public.netz_orte ob on ob.spiel = k.spiel and ob.id = k.b and ob.aktiv
                                    where k.spiel = s.id), '[]'::jsonb)))
              from public.spiele s where s.art = 'haupt' and s.aktiv), '{}'::jsonb),
    'gruppen', coalesce((select jsonb_object_agg(g.kod, g.bereich)
                from public.katalog_gruppen g
                where g.ober is null
                  and g.edition = (select max(e.edition) from public.katalog_editionen e where e.status = 'aktiv')), '{}'::jsonb),
    'regeln', public.spiel_regeln_lesen(),
    -- 64-03a: pozdrav i tekst po kolodvoru na jeziku igre (spiele.sprache de-DE → de)
    'texte', coalesce((select jsonb_object_agg(s.id, coalesce((select jsonb_object_agg(x.ort, jsonb_build_object('gruss', x.gruss, 'text', x.text))
                                   from public.netz_texte x
                                   join public.netz_orte o on o.spiel = x.spiel and o.id = x.ort and o.aktiv
                                   where x.spiel = s.id and x.sprache = left(s.sprache, 2)), '{}'::jsonb))
              from public.spiele s where s.art = 'haupt' and s.aktiv), '{}'::jsonb)
  );
$$;
revoke all on function public.spiel_daten_lesen() from public;
grant execute on function public.spiel_daten_lesen() to anon, authenticated, service_role;

create or replace function public.admin_netz(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.spiele where id = p_spiel) then raise exception 'admin:netz_spiel'; end if;
  return jsonb_build_object(
    'spiel', (select jsonb_build_object('id', s.id, 'name', s.name, 'kurz', coalesce(s.kurz, s.name), 'pfad', s.pfad, 'einstieg', s.einstieg,
                                        'domain', s.domain, 'start', s.start, 'sprache', s.sprache, 'zeitzone', s.zeitzone, 'trasse', s.trasse)
              from public.spiele s where s.id = p_spiel),
    'orte', coalesce((select jsonb_agg(jsonb_build_object('id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon, 'land', o.land,
                                         'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia, 'endpunkt', o.endpunkt, 'aktiv', o.aktiv,
                                         'reihenfolge', o.reihenfolge, 'geaendert', o.geaendert)
                                       order by o.reihenfolge nulls last, o.id)
                      from public.netz_orte o where o.spiel = p_spiel), '[]'::jsonb),
    'kanten', coalesce((select jsonb_agg(jsonb_build_array(k.a, k.b, k.km) order by k.a, k.b)
                        from public.netz_kanten k where k.spiel = p_spiel), '[]'::jsonb),
    -- 64-03a: tekstovi kolodvora po jeziku { "<kolodvor>": { "<jezik>": { gruss, text, qa } } }
    'texte', coalesce((select jsonb_object_agg(t.ort, t.j) from (
                 select x.ort, jsonb_object_agg(x.sprache, jsonb_build_object('gruss', x.gruss, 'text', x.text, 'qa', x.qa)) j
                 from public.netz_texte x where x.spiel = p_spiel group by x.ort) t), '{}'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.admin_email, 'aktion', p.aktion, 'ziel', p.ziel, 'daten', p.daten)
                                          order by p.id desc)
                         from (select * from public.admin_protokoll
                               where aktion in ('netz', 'spiel') and daten ->> 'spiel' = p_spiel order by id desc limit 30) p), '[]'::jsonb)
  );
end;
$$;
revoke all on function public.admin_netz(text) from public, anon;
grant execute on function public.admin_netz(text) to authenticated;

create or replace function public.admin_netz_text_speichern(p_spiel text, p_ort text, p_sprache text, p_gruss text, p_text text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  alt public.netz_texte;
  v_gruss text := btrim(coalesce(p_gruss, ''));
  v_text text := btrim(coalesce(p_text, ''));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.netz_orte where spiel = p_spiel and id = p_ort) then raise exception 'admin:netz_kante'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  if length(v_gruss) > 60 or length(v_text) > 400 then raise exception 'admin:netz_text'; end if;
  select * into alt from public.netz_texte where spiel = p_spiel and ort = p_ort and sprache = p_sprache for update;
  if v_gruss = '' and v_text = '' then
    delete from public.netz_texte where spiel = p_spiel and ort = p_ort and sprache = p_sprache;
  else
    insert into public.netz_texte as x (spiel, ort, sprache, gruss, text, qa, geaendert)
    values (p_spiel, p_ort, p_sprache, v_gruss, v_text, 'mensch', now())
    on conflict (spiel, ort, sprache) do update set gruss = excluded.gruss, text = excluded.text, qa = 'mensch', geaendert = now();
  end if;
  perform public.admin_protokoll_schreiben('netz', null, p_ort || ' (' || p_sprache || ')', jsonb_build_object('spiel', p_spiel, 'ort', p_ort, 'sprache', p_sprache,
    'alt', case when alt.ort is null then null else jsonb_build_object('gruss', alt.gruss, 'text', alt.text) end,
    'neu', jsonb_build_object('gruss', v_gruss, 'text', v_text)));
  return public.admin_netz(p_spiel);
end;
$$;
revoke all on function public.admin_netz_text_speichern(text, text, text, text, text) from public, anon;
grant execute on function public.admin_netz_text_speichern(text, text, text, text, text) to authenticated;
