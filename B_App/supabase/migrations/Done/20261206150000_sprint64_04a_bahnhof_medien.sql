-- Sprint 64-04a (Supabase = jedini izvor istine): slike i činjenice kolodvora iz content/routen/bahnhof_medien.yaml u bazu i Storage.
--   netz_orte + einwohner, einwohner_stand, hoehe_m   – činjenice kao BROJEVI (dosad tekst „263.703 Einwohner“, „173 m über dem Meer“):
--                                                       rečenicu na jeziku igrača slaže tekst sučelja (bahnhof.einwohner / bahnhof.hoehe)
--   netz_orte + bild_datei, bild_autor, bild_lizenz, bild_lizenz_url, bild_seite, bild_freigabe – slika u Storageu (bucket 'bahnhof', javan)
--   storage bucket 'bahnhof'                         – javno čitanje; upload samo admin (do 2 MB, jpeg/webp/png)
--   spiel_daten_lesen, admin_netz, admin_netz_ort_speichern – dopunjeni (slika samo kad je odobrena)
-- Punjenje: 81 kolodvora mreže (činjenice, podaci slike). Same slike u Storage: jednom `npm run supabase:bahnhof` (web/).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno – postojeće vrijednosti se ne prepisuju).

alter table public.netz_orte
  add column if not exists einwohner integer,
  add column if not exists einwohner_stand date,
  add column if not exists hoehe_m integer,
  add column if not exists bild_datei text,        -- putanja u bucketu 'bahnhof' (npr. koeln.jpg)
  add column if not exists bild_autor text,
  add column if not exists bild_lizenz text,
  add column if not exists bild_lizenz_url text,
  add column if not exists bild_seite text,        -- stranica slike na Wikimedia Commons
  add column if not exists bild_freigabe boolean not null default false;
comment on column public.netz_orte.bild_freigabe is '64-04a: slika se objavljuje samo kad je odobrena (i ima autora i licencu)';

update public.netz_orte n set
  einwohner = coalesce(n.einwohner, v.ew), einwohner_stand = coalesce(n.einwohner_stand, v.stand), hoehe_m = coalesce(n.hoehe_m, v.hoehe),
  bild_datei = coalesce(n.bild_datei, v.datei), bild_autor = coalesce(n.bild_autor, v.autor), bild_lizenz = coalesce(n.bild_lizenz, v.lizenz),
  bild_lizenz_url = coalesce(n.bild_lizenz_url, v.lizenz_url), bild_seite = coalesce(n.bild_seite, v.seite),
  bild_freigabe = n.bild_freigabe or (v.freigabe and v.datei is not null)
from (values
  ('muenchen', 1505036, '2025-12-31'::date, 519, 'muenchen.jpg', 'Thomas Wolf, www.foto-tw.de', 'CC BY-SA 3.0 de', 'https://creativecommons.org/licenses/by-sa/3.0/de/deed.en', 'https://commons.wikimedia.org/wiki/File:Stadtbild_M%C3%BCnchen.jpg', true),
  ('nuernberg', 531159, '2025-12-31'::date, 209, 'nuernberg.jpg', 'YuTrofimov', 'CC BY 3.0', 'https://creativecommons.org/licenses/by/3.0', 'https://commons.wikimedia.org/wiki/File:Nuremberg,_view_from_Sinwell_Tower_2012.06.16_-_panoramio.jpg', true),
  ('augsburg', 301786, '2025-12-31'::date, 489, 'augsburg.jpg', 'Diego Delso', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Plaza_del_Ayuntamiento,_Augsburgo,_Alemania,_2021-06-04,_DD_32-34_HDR.jpg', true),
  ('regensburg', 151517, '2025-12-31'::date, 346, 'regensburg.jpg', 'No machine-readable author provided. Grizurgbg assumed (based on copyright claims).', 'CC BY-SA 3.0', 'http://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Regensburg_08_2006_2.jpg', true),
  ('wuerzburg', 133753, '2025-12-31'::date, 177, 'wuerzburg.jpg', 'H. Helmlechner', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Dom_R1.jpg', true),
  ('ingolstadt', 140799, '2025-12-31'::date, 374, 'ingolstadt.jpg', '-wuppertaler', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:GER_Ingolstadt_Rathausplatz_013.jpg', true),
  ('bamberg', 77218, '2025-12-31'::date, 262, 'bamberg.jpg', 'Ermell', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Wasserschloss-Villa-Concordia-P3100010.jpg', true),
  ('bayreuth', 72919, '2025-12-31'::date, 344, 'bayreuth.jpg', 'Michael Sander', 'CC BY-SA 3.0', 'http://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Marktplatz_Bayreuth.JPG', true),
  ('passau', 53523, '2025-12-31'::date, 312, 'passau.jpg', 'C.Stadler/Bwag', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Passau_-_Dom_(1).JPG', true),
  ('bad_fuessing', 8062, '2025-12-31'::date, 320, 'bad_fuessing.jpg', 'Benreis', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Johannesbad_%C3%9Cberblick.JPG', true),
  ('berchtesgaden', 7697, '2025-12-31'::date, 520, 'berchtesgaden.jpg', 'Bbb', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Bgd_PanoZentrum.jpg', true),
  ('garmisch', 28088, '2025-12-31'::date, 708, 'garmisch.jpg', 'Milei.vencel', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Garmisch_P.jpg', true),
  ('fuessen', 15334, '2025-12-31'::date, 808, 'fuessen.jpg', 'Wolkenkratzer', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:F%C3%BCssen_-.JPG', true),
  ('lindau', 25702, '2025-12-31'::date, 401, 'lindau.jpg', 'Edda Praefcke', 'CC BY 2.5', 'https://creativecommons.org/licenses/by/2.5', 'https://commons.wikimedia.org/wiki/File:Lindau_Insel_Luftbild3.jpg', true),
  ('stuttgart', 609365, '2025-12-31'::date, 245, 'stuttgart.jpg', 'Julian Herzog (Website)', 'CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0', 'https://commons.wikimedia.org/wiki/File:Neues_Schloss_Schlossplatzspringbrunnen_Jubil%C3%A4umss%C3%A4ule_Schlossplatz_Stuttgart_2015_01.jpg', true),
  ('mannheim', 319536, '2025-12-31'::date, 97, 'mannheim.jpg', 'Simsalabimbam', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Mannheim-2014-Friedrichsplatz%2BWasserturm-MA-054-059.jpg', true),
  ('karlsruhe', 309247, '2025-12-31'::date, 121, 'karlsruhe.jpg', 'A.Savin', 'FAL', 'http://artlibre.org/licence/lal/en', 'https://commons.wikimedia.org/wiki/File:Karlsruhe_asv2022-10_img07_Schloss_Karlsruhe.jpg', true),
  ('freiburg', 238299, '2025-12-31'::date, 278, 'freiburg.jpg', 'H.Helmlechner', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Schlossbergblick_Freiburg_i._B._14.jpg', true),
  ('heidelberg', 156092, '2025-12-31'::date, 114, 'heidelberg.jpg', 'Miholz', 'CC BY-SA 3.0', 'http://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Heidelberg_corr.jpg', true),
  ('heilbronn', 132516, '2025-12-31'::date, 157, 'heilbronn.jpg', 'Joachim Köhler', 'CC BY-SA 3.0', 'http://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Rathaus_HN.JPG', true),
  ('ulm', 130288, '2025-12-31'::date, 481, 'ulm.jpg', 'Candidus', 'Public domain', null, 'https://commons.wikimedia.org/wiki/File:Ulm_Donauschwabenufer1.jpg', true),
  ('tuebingen', 92607, '2025-12-31'::date, 338, 'tuebingen.jpg', 'Berthold Werner', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:T%C3%BCbingen_Neckarfront_BW_2015-04-27_15-31-07.jpg', true),
  ('konstanz', 86691, '2025-12-31'::date, 402, 'konstanz.jpg', 'W. Bulach', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:00_8921_Konstanz_-_Bodensee.jpg', true),
  ('goeppingen', 58678, '2025-12-31'::date, 323, 'goeppingen.jpg', 'Presseabteilung Stadt Göppingen, retouched by AM (talk)', 'Public domain', null, 'https://commons.wikimedia.org/wiki/File:Goeppingen_Hohenstaufen_retouched.jpg', true),
  ('baden_baden', 56952, '2025-12-31'::date, 181, 'baden_baden.jpg', 'A.Savin', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Baden-Baden_10-2015_img24_Stiftskirche.jpg', true),
  ('koeln', 1025523, '2025-12-31'::date, 59, 'koeln.jpg', 'Thomas Wolf, www.foto-tw.de', 'CC BY-SA 3.0 de', 'https://creativecommons.org/licenses/by-sa/3.0/de/deed.en', 'https://commons.wikimedia.org/wiki/File:Stadtbild_K%C3%B6ln_(50MP).jpg', true),
  ('duesseldorf', 619444, '2025-12-31'::date, 38, 'duesseldorf.jpg', 'Kai Pilger', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:D%C3%BCsseldorf_Panorama.jpg', true),
  ('dortmund', 600880, '2025-12-31'::date, 103, 'dortmund.jpg', 'Alexandra Fakiri', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Dortmund_-_Altes_Stadthaus,_Dortmund_-_20180305155944.jpg', true),
  ('essen', 573618, '2025-12-31'::date, 116, 'essen.jpg', 'Drdavid41', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Aerial_view_of_Essen.jpg', true),
  ('bonn', 323587, '2025-12-31'::date, 60, 'bonn.jpg', 'Thomas Wolf (Der Wolf im Wald)', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Altes_Rathaus_Bonn.jpg', true),
  ('bielefeld', 331419, '2025-12-31'::date, 118, 'bielefeld.jpg', 'InnovativeSights', 'CC BY-SA 3.0', 'http://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Sparrenburg_innovative_sights.JPG', true),
  ('muenster', 306368, '2025-12-31'::date, 60, 'muenster.jpg', 'Mbdortmund', 'GFDL 1.2', 'http://www.gnu.org/licenses/old-licenses/fdl-1.2.html', 'https://commons.wikimedia.org/wiki/File:Muenster-100725-16079-Lamberti.jpg', true),
  ('aachen', 263703, '2025-12-31'::date, 173, 'aachen.jpg', 'CEphoto, Uwe Aranas', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Aachen_Germany_Imperial-Cathedral-01.jpg', true),
  ('paderborn', 155906, '2025-12-31'::date, 94, 'paderborn.jpg', 'A.Savin', 'FAL', 'http://artlibre.org/licence/lal/en', 'https://commons.wikimedia.org/wiki/File:Paderborn_Dom_asv2024-05_img13.jpg', true),
  ('siegen', 102450, '2025-12-31'::date, 267, 'siegen.jpg', 'ngocchat1014', 'CC BY 3.0', 'https://creativecommons.org/licenses/by/3.0', 'https://commons.wikimedia.org/wiki/File:Siegen_-_panoramio_(9).jpg', true),
  ('hannover', 522803, '2025-12-31'::date, 55, 'hannover.jpg', 'Thomas Wolf, www.foto-tw.de', 'CC BY-SA 3.0 de', 'https://creativecommons.org/licenses/by-sa/3.0/de/deed.en', 'https://commons.wikimedia.org/wiki/File:Neues_Rathaus_Hannover_2013.jpg', true),
  ('braunschweig', 252811, '2025-12-31'::date, 75, 'braunschweig.jpg', 'Igge', 'CC BY-SA 3.0', 'http://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Braunschweig_Kohlmarkt.jpg', true),
  ('oldenburg', 177055, '2025-12-31'::date, 4, 'oldenburg.jpg', 'No machine-readable author provided. Marvins21~commonswiki assumed (based on copyright claims).', 'CC BY-SA 3.0', 'http://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Schlosswache_mit_Lambertikirche.jpg', true),
  ('osnabrueck', 166257, '2025-12-31'::date, 63, 'osnabrueck.jpg', 'Jusos', 'Public domain', null, 'https://commons.wikimedia.org/wiki/File:Osnabr%C3%BCck_S%C3%BCden.JPG', true),
  ('goettingen', 130521, '2025-12-31'::date, 150, 'goettingen.jpg', 'Daniel Schwen', 'CC BY 2.5', 'https://creativecommons.org/licenses/by/2.5', 'https://commons.wikimedia.org/wiki/File:Goettingen_Marktplatz_Oct06_Antilived.jpg', true),
  ('lueneburg', 74502, '2025-12-31'::date, 17, 'lueneburg.jpg', 'Christian Fischer', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Kirche_St_Johannis_Lueneburg.jpg', true),
  ('emden', 49009, '2025-12-31'::date, 1, 'emden.jpg', 'Matthias Süßen', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Rathaus_Emden-msu--5641.jpg', true),
  ('goslar', 47454, '2025-12-31'::date, 255, 'goslar.jpg', 'A.Savin', 'FAL', 'http://artlibre.org/licence/lal/en', 'https://commons.wikimedia.org/wiki/File:Goslar_asv2022-06_img29_Rathaus.jpg', true),
  ('frankfurt', 760656, '2025-12-31'::date, 112, 'frankfurt.jpg', 'Jörg Braukmann', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Blick_vom_Kaiserdom_%C3%BCber_Frankfurt_zur_Skyline.jpg', true),
  ('wiesbaden', 288584, '2025-12-31'::date, 117, 'wiesbaden.jpg', 'Martin Kraft', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:MK29818_Wiesbaden.jpg', true),
  ('kassel', 196799, '2025-12-31'::date, 176, 'kassel.jpg', 'W. Bulach', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:00_1189_Blick_vom_Bergpark_Wilhelmsh%C3%B6he,_Kassel.jpg', true),
  ('marburg', 73571, '2025-12-31'::date, 186, 'marburg.jpg', 'Heinrich Stürzl', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Marburg_Oberstadt_von_SO_(cropped).jpg', true),
  ('fulda', 65755, '2025-12-31'::date, 261, 'fulda.jpg', 'Raimond Spekking', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Kathedrale_Fulda-6385.jpg', true),
  ('leipzig', 615932, '2025-12-31'::date, 110, 'leipzig.jpg', 'Tuxyso', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Innenstadt_Leipzig_mit_Thomaskirche_von_Panorama_Tower_2013.jpg', true),
  ('dresden', 562764, '2025-12-31'::date, 126, 'dresden.jpg', 'Bgabel', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:DD-canaletto-blick.jpg', true),
  ('chemnitz', 247252, '2025-12-31'::date, 298, 'chemnitz.jpg', 'Kora27', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Schlo%C3%9Fkirche_am_Schlo%C3%9Fteich.jpg', true),
  ('zwickau', 86405, '2025-12-31'::date, 267, 'zwickau.jpg', 'André Karwath aka Aka', 'CC BY-SA 2.5', 'https://creativecommons.org/licenses/by-sa/2.5', 'https://commons.wikimedia.org/wiki/File:Zwickau_Hauptmarkt_Panorama.jpg', true),
  ('goerlitz', 55065, '2025-12-31'::date, 201, 'goerlitz.jpg', 'Schläsinger', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Altstadtbr%C3%BCcke_und_Peterskirche_in_G%C3%B6rlitz.jpg', true),
  ('mainz', 223888, '2025-12-31'::date, 94, 'mainz.jpg', 'Ansgar Koreng', 'CC BY-SA 3.0 de', 'https://creativecommons.org/licenses/by-sa/3.0/de/deed.en', 'https://commons.wikimedia.org/wiki/File:Theodor-Heuss-Br%C3%BCcke,_1902231957,_ako.jpg', true),
  ('koblenz', 113020, '2025-12-31'::date, 73, 'koblenz.jpg', 'Taxiarchos228', 'FAL', 'http://artlibre.org/licence/lal/en', 'https://commons.wikimedia.org/wiki/File:Koblenz_-_Panorama_von_Festung_Ehrenbreitstein.jpg', true),
  ('trier', 105054, '2025-12-31'::date, 141, 'trier.jpg', 'Wolkenkratzer', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Trier_126x.jpg', true),
  ('kaiserslautern', 100247, '2025-12-31'::date, 251, 'kaiserslautern.jpg', 'EPei', 'CC BY-SA 3.0', 'http://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Kaiserslautern_19.JPG', true),
  ('kiel', 251842, '2025-12-31'::date, 5, 'kiel.jpg', 'Klaas Ole Kürtz (Drbashir117)', 'CC BY-SA 2.5', 'https://creativecommons.org/licenses/by-sa/2.5', 'https://commons.wikimedia.org/wiki/File:KielerStadtzentrumLuftaufnahme.jpg', true),
  ('luebeck', 217061, '2025-12-31'::date, 13, 'luebeck.jpg', 'Christian Wolf (www.c-w-design.de)', 'CC BY-SA 3.0 de', 'https://creativecommons.org/licenses/by-sa/3.0/de/deed.en', 'https://commons.wikimedia.org/wiki/File:Holstentor_in_L%C3%BCbeck_Frontseite_-_Zuschnitt.jpg', true),
  ('flensburg', 95568, '2025-12-31'::date, 12, 'flensburg.jpg', 'Wolfgang Pehlemann', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Luftbild_Flensburg_Schleswig-Holstein_Zentrum_Stadthafen_Foto_2012_Wolfgang_Pehlemann_Steinberg-Ostsee_IMG_6187.jpg', true),
  ('sylt', 18118, '2019-12-31'::date, 0, 'sylt.jpg', 'Ralf Roletschek', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:13-09-29-nordfriesisches-wattenmeer-RalfR-05.jpg', true),
  ('rostock', 204929, '2025-12-31'::date, 18, 'rostock.jpg', 'A.Savin', 'FAL', 'http://artlibre.org/licence/lal/en', 'https://commons.wikimedia.org/wiki/File:Rostock_asv2018-05_img38_NeuerMarkt.jpg', true),
  ('schwerin', 97922, '2025-12-31'::date, 52, 'schwerin.jpg', 'Moahim', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:2019_-_Schweriner_Schloss_-_1.jpg', true),
  ('neubrandenburg', 59494, '2025-12-31'::date, 20, 'neubrandenburg.jpg', 'Ch.Pagenkopf', 'CC BY-SA 3.0', 'http://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Neubrandenburg_Stargarder_Tor.jpg', true),
  ('ruegen', 67526, '2010-12-31'::date, 161, 'ruegen.jpg', 'NASA', 'Public domain', null, 'https://commons.wikimedia.org/wiki/File:Satellite_Image_of_Ruegen.jpg', true),
  ('potsdam', 185137, '2025-12-31'::date, 35, 'potsdam.jpg', 'Paul Korecky', 'CC BY-SA 2.0', 'https://creativecommons.org/licenses/by-sa/2.0', 'https://commons.wikimedia.org/wiki/File:2018-08-10_DE_Potsdam,_Havel,_Potsdamer_Stadtschloss,_Charlottenhof_05609390_(49952695592).jpg', true),
  ('cottbus', 95140, '2025-12-31'::date, 76, 'cottbus.jpg', 'A.Savin', 'FAL', 'http://artlibre.org/licence/lal/en', 'https://commons.wikimedia.org/wiki/File:Cottbus_07-2017_img23_Altmarkt.jpg', true),
  ('frankfurt_oder', 56586, '2025-12-31'::date, 40, 'frankfurt_oder.jpg', 'A.Savin', 'FAL', 'http://artlibre.org/licence/lal/en', 'https://commons.wikimedia.org/wiki/File:FrankfurtOder_asv2022-07_img01_Holy_Cross_Church.jpg', true),
  ('neuruppin', 31887, '2025-12-31'::date, 44, 'neuruppin.jpg', 'A.Savin', 'FAL', 'http://artlibre.org/licence/lal/en', 'https://commons.wikimedia.org/wiki/File:Neuruppin_Anleger_und_Parzival_asv2023-11.jpg', true),
  ('magdeburg', 244494, '2025-12-31'::date, 64, 'magdeburg.jpg', 'Olivier Cleynen', 'CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0', 'https://commons.wikimedia.org/wiki/File:Aerial_view_of_Magdeburg.jpg', true),
  ('halle', 226186, '2025-12-31'::date, 87, 'halle.jpg', 'Catatine', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Halle-view_Zoo.JPG', true),
  ('wittenberg', 44937, '2025-12-31'::date, 67, 'wittenberg.jpg', 'Rolf Kranz', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Lutherstadt_Wittenberg,_Denkmalensemble_Markt.jpg', true),
  ('wernigerode', 31835, '2025-12-31'::date, 242, 'wernigerode.jpg', 'FrankBothe', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Wernigerode_am_Harz.JPG', true),
  ('erfurt', 217159, '2025-12-31'::date, 194, 'erfurt.jpg', 'Steffen Prößdorf', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:2021-09-16_Erfurt_bei_Nacht_1DX_3974_by_Stepro.jpg', true),
  ('jena', 109353, '2025-12-31'::date, 143, 'jena.jpg', 'Henry Mühlpfordt', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Zentrum_Jenas_2008-05-24.JPG', true),
  ('eisenach', 40505, '2025-12-31'::date, 215, 'eisenach.jpg', 'Westerdam', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Eisenach_von_G%C3%B6pelskuppe.jpg', true),
  ('berlin', 3700577, '2025-12-31'::date, 34, 'berlin.jpg', 'Thomas Wolf, www.foto-tw.de', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Cityscape_Berlin.jpg', true),
  ('hamburg', 1869473, '2025-12-31'::date, 6, 'hamburg.jpg', 'kallerna', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://commons.wikimedia.org/wiki/File:Hamburg_view_St._Nikolai.jpg', true),
  ('bremen', 588413, '2025-12-31'::date, 11, 'bremen.jpg', 'Klaus Grünberg', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Bremen-rathaus-dom-buergerschaft.jpg', true),
  ('bremerhaven', 118502, '2025-12-31'::date, 2, 'bremerhaven.jpg', 'Tuxyso', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0', 'https://commons.wikimedia.org/wiki/File:Havenwelten_%C3%9Cberblick_Bremerhaven_2013.jpg', true),
  ('saarbruecken', 182859, '2025-12-31'::date, 190, 'saarbruecken.jpg', 'Dirk Weishaar', 'CC BY-SA 3.0', 'http://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:SB-Rathaus.jpg', true)
) as v (id, ew, stand, hoehe, datei, autor, lizenz, lizenz_url, seite, freigabe)
where n.spiel = 'de' and n.id = v.id;

do $$
begin
  if exists (select 1 from information_schema.schemata where schema_name = 'storage') then
    insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
    values ('bahnhof', 'bahnhof', true, 2097152, array['image/jpeg', 'image/webp', 'image/png'])
    on conflict (id) do update set public = true, file_size_limit = 2097152, allowed_mime_types = array['image/jpeg', 'image/webp', 'image/png'];
    execute 'drop policy if exists bahnhof_admin_upload on storage.objects';
    execute 'create policy bahnhof_admin_upload on storage.objects for insert to authenticated with check (bucket_id = ''bahnhof'' and public.is_admin())';
  end if;
end $$;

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
                                    'land', o.land, 'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia, 'wikidata', o.wikidata,
                                    -- 64-04a: činjenice i slika (samo odobrena) za stranice kolodvora
                                    'einwohner', o.einwohner, 'einwohner_stand', o.einwohner_stand, 'hoehe_m', o.hoehe_m,
                                    'bild_datei', case when o.bild_freigabe then o.bild_datei end, 'bild_autor', case when o.bild_freigabe then o.bild_autor end,
                                    'bild_lizenz', case when o.bild_freigabe then o.bild_lizenz end, 'bild_lizenz_url', case when o.bild_freigabe then o.bild_lizenz_url end,
                                    'bild_seite', case when o.bild_freigabe then o.bild_seite end)) order by o.reihenfolge nulls last, o.id)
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
                                   where x.spiel = s.id and x.sprache = left(s.sprache, 2) and (x.gruss <> '' or x.text <> '')), '{}'::jsonb))
              from public.spiele s where s.art = 'haupt' and s.aktiv), '{}'::jsonb),
    -- 64-03b: nazivi i tekstovi po jeziku za prikaz na jeziku igrača { "<igra>": { "<kolodvor>": { "<jezik>": { name?, text? } } } }
    'texte_i18n', coalesce((select jsonb_object_agg(s.id, coalesce((select jsonb_object_agg(t.ort, t.j) from (
                     select x.ort, jsonb_object_agg(x.sprache, jsonb_strip_nulls(jsonb_build_object('name', x.name, 'text', nullif(x.text, '')))) j
                     from public.netz_texte x
                     join public.netz_orte o on o.spiel = x.spiel and o.id = x.ort and o.aktiv
                     where x.spiel = s.id and x.sprache <> left(s.sprache, 2) and (x.name is not null or x.text <> '')
                     group by x.ort) t), '{}'::jsonb))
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
                                         'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia, 'wikidata', o.wikidata, 'endpunkt', o.endpunkt,
                                         'einwohner', o.einwohner, 'einwohner_stand', o.einwohner_stand, 'hoehe_m', o.hoehe_m, 'bild_datei', o.bild_datei,
                                         'bild_autor', o.bild_autor, 'bild_lizenz', o.bild_lizenz, 'bild_lizenz_url', o.bild_lizenz_url, 'bild_seite', o.bild_seite,
                                         'bild_freigabe', o.bild_freigabe, 'aktiv', o.aktiv,
                                         'reihenfolge', o.reihenfolge, 'geaendert', o.geaendert)
                                       order by o.reihenfolge nulls last, o.id)
                      from public.netz_orte o where o.spiel = p_spiel), '[]'::jsonb),
    'kanten', coalesce((select jsonb_agg(jsonb_build_array(k.a, k.b, k.km) order by k.a, k.b)
                        from public.netz_kanten k where k.spiel = p_spiel), '[]'::jsonb),
    -- 64-03a: tekstovi kolodvora po jeziku { "<kolodvor>": { "<jezik>": { gruss, text, qa } } }
    'texte', coalesce((select jsonb_object_agg(t.ort, t.j) from (
                 select x.ort, jsonb_object_agg(x.sprache, jsonb_build_object('name', x.name, 'gruss', x.gruss, 'text', x.text, 'qa', x.qa)) j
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

create or replace function public.admin_netz_ort_speichern(p_spiel text, p_ort jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_id text := lower(btrim(coalesce(p_ort ->> 'id', '')));
  alt public.netz_orte;
  neu public.netz_orte;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.spiele where id = p_spiel) then raise exception 'admin:netz_spiel'; end if;
  if v_id !~ '^[a-z][a-z0-9_]{1,40}$' then raise exception 'admin:netz_id'; end if;
  if length(btrim(coalesce(p_ort ->> 'name', ''))) not between 1 and 80 then raise exception 'admin:netz_name'; end if;
  if coalesce(p_ort ->> 'typ', '') not in ('metropole', 'grossstadt', 'stadt', 'natur') then raise exception 'admin:netz_typ'; end if;
  if jsonb_typeof(p_ort -> 'lat') is distinct from 'number' or jsonb_typeof(p_ort -> 'lon') is distinct from 'number'
     or (p_ort ->> 'lat')::float8 not between -90 and 90 or (p_ort ->> 'lon')::float8 not between -180 and 180 then
    raise exception 'admin:netz_koordinaten';
  end if;
  if jsonb_typeof(p_ort -> 'einwohner_tsd') not in ('number', 'null') and p_ort ? 'einwohner_tsd' then raise exception 'admin:netz_einwohner'; end if;
  if nullif(btrim(coalesce(p_ort ->> 'wikidata', '')), '') !~ '^Q[0-9]{1,12}$' then raise exception 'admin:netz_wikidata'; end if;
  -- 64-04a: činjenice (brojevi) i slika; odobrena slika mora imati datoteku, autora i licencu
  if (jsonb_typeof(p_ort -> 'einwohner') not in ('number', 'null') and p_ort ? 'einwohner')
     or (jsonb_typeof(p_ort -> 'hoehe_m') not in ('number', 'null') and p_ort ? 'hoehe_m') then raise exception 'admin:netz_fakten'; end if;
  if nullif(p_ort ->> 'einwohner_stand', '') !~ '^\d{4}-\d{2}-\d{2}$' then raise exception 'admin:netz_fakten'; end if;
  if coalesce((p_ort ->> 'bild_freigabe')::boolean, false)
     and (nullif(btrim(coalesce(p_ort ->> 'bild_datei', '')), '') is null or nullif(btrim(coalesce(p_ort ->> 'bild_autor', '')), '') is null
          or nullif(btrim(coalesce(p_ort ->> 'bild_lizenz', '')), '') is null) then
    raise exception 'admin:netz_bild';
  end if;

  select * into alt from public.netz_orte where spiel = p_spiel and id = v_id for update;
  insert into public.netz_orte as o (spiel, id, name, typ, lat, lon, land, einwohner_tsd, wikipedia, wikidata, endpunkt, aktiv, reihenfolge, geaendert,
                                     einwohner, einwohner_stand, hoehe_m, bild_datei, bild_autor, bild_lizenz, bild_lizenz_url, bild_seite, bild_freigabe)
  values (p_spiel, v_id, btrim(p_ort ->> 'name'), p_ort ->> 'typ', (p_ort ->> 'lat')::float8, (p_ort ->> 'lon')::float8,
          nullif(btrim(coalesce(p_ort ->> 'land', '')), ''), (p_ort ->> 'einwohner_tsd')::numeric::int,
          nullif(btrim(coalesce(p_ort ->> 'wikipedia', '')), ''), nullif(btrim(coalesce(p_ort ->> 'wikidata', '')), ''),
          coalesce((p_ort ->> 'endpunkt')::boolean, true), coalesce((p_ort ->> 'aktiv')::boolean, true),
          (select coalesce(max(reihenfolge), 0) + 1 from public.netz_orte where spiel = p_spiel), now(),
          (p_ort ->> 'einwohner')::numeric::int, nullif(p_ort ->> 'einwohner_stand', '')::date, (p_ort ->> 'hoehe_m')::numeric::int,
          nullif(btrim(coalesce(p_ort ->> 'bild_datei', '')), ''), nullif(btrim(coalesce(p_ort ->> 'bild_autor', '')), ''),
          nullif(btrim(coalesce(p_ort ->> 'bild_lizenz', '')), ''), nullif(btrim(coalesce(p_ort ->> 'bild_lizenz_url', '')), ''),
          nullif(btrim(coalesce(p_ort ->> 'bild_seite', '')), ''), coalesce((p_ort ->> 'bild_freigabe')::boolean, false))
  on conflict (spiel, id) do update set
    name = excluded.name, typ = excluded.typ, lat = excluded.lat, lon = excluded.lon, land = excluded.land,
    einwohner_tsd = excluded.einwohner_tsd, wikipedia = excluded.wikipedia, wikidata = excluded.wikidata, endpunkt = excluded.endpunkt, aktiv = excluded.aktiv,
    einwohner = excluded.einwohner, einwohner_stand = excluded.einwohner_stand, hoehe_m = excluded.hoehe_m, bild_datei = excluded.bild_datei,
    bild_autor = excluded.bild_autor, bild_lizenz = excluded.bild_lizenz, bild_lizenz_url = excluded.bild_lizenz_url, bild_seite = excluded.bild_seite,
    bild_freigabe = excluded.bild_freigabe,
    geaendert = now()                                   -- redoslijed postojeće stanice ostaje (boje polja)
  returning * into neu;

  perform public.admin_protokoll_schreiben('netz', null, neu.name, jsonb_build_object('spiel', p_spiel, 'ort', v_id,
    'alt', case when alt.id is null then null else to_jsonb(alt) - 'geaendert' - 'spiel' end, 'neu', to_jsonb(neu) - 'geaendert' - 'spiel'));
  return public.admin_netz(p_spiel);
end;
$$;
revoke all on function public.admin_netz_ort_speichern(text, jsonb) from public, anon;
grant execute on function public.admin_netz_ort_speichern(text, jsonb) to authenticated;
