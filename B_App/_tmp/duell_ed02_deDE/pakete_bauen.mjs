// Duel ed_02 de-DE: iz baza.json (izvoz iz baze, samo čitanje, 9. 12. 2026) slaže pakete p_NNN.txt (≤ 60 pojmova)
// + plan.json (paket → pitanje, šifre, izlazna datoteka). Pilot pitanja (4) se preskaču – preuzimaju se iz ../duell_ed02_pilot/sonnet/.
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/_tmp/duell_ed02_deDE';
const txt = fs.readFileSync(`${D}/baza.json`, 'utf8');
const rows = JSON.parse(txt.slice(txt.indexOf('{'))).rows;
const PILOT = [];
const MAX = 60;

const GRUPPE = {
 "10": "Auto & Technik: Karosserieteile, VW-Modelle, Betriebsstoffe, Tankstelle, Verkehrszeichen, Handyzubehör, Smart Home. Deutscher Blick: TÜV, ADAC, Autobahn, Führerscheinprüfung, deutsche Automarken.",
 "11": "Gesundheit & Körper: Hausapotheke, Wunden, Knochen, Hand und Fuß, Hausmittel, Schmerzen, Frisuren. Deutscher Blick: Hausarzt, Apotheke, Krankenkasse, Omas Hausmittel, Biologieunterricht.",
 "12": "Kleidung & Mode: Winterkleidung, Hosen, Kleider und Röcke, Nähen, Accessoires, Luxusmarken, Arbeitskleidung. Alltagswörter wie in Deutschland üblich; deutsche Marken (Adidas, Puma, Hugo Boss, Jil Sander).",
 "13": "Film, Fernsehen & Märchen: Detektive und Kommissare, Grimm- und Andersen-Märchen, Pixar/DreamWorks, Genres, Regisseure, Zeichentrickserien. Deutscher Blick: Tatort, Derrick, Grimm als deutsches Kulturgut, deutsche Synchrontitel, deutsche Regisseure.",
 "14": "Musik: Instrumente, Musiktheorie, Genres, lateinamerikanische Tänze, Musicals, klassische Werke, Jazz und Soul. Deutscher Blick: Bach, Beethoven, Schlager, Let's Dance, Musicals in Hamburg, Musikunterricht.",
 "15": "Schule & Kindheit: Mathe-Themen, Menschen in der Schule, Schreibwaren, Partyspiele, Spielzeug, Ausreden, Jugendzimmer. Deutsches Schulsystem (Grundschule, Gymnasium, Abitur, Klassenlehrer, Hausmeister), Kindergeburtstag, Schultüte.",
 "16": "Digitales: Apps, Handyfunktionen, Messenger, soziale Medien, Spielkonsolen, Computerteile, Onlineshopping. Frage, was es tut und wer es macht – so wie ein durchschnittlicher Nutzer in Deutschland es kennt.",
 "17": "Feste & Bräuche: Weihnachtsgeschenke, Glühwein und Weihnachtsgewürze, Jahrmarkt/Kirmes, Frühlingsboten, Feiertage, Geburtstag, Halloween. Deutscher Blick: Weihnachtsmarkt, Adventskalender, Nikolaus, Karneval/Fasching, Oktoberfest, Ostern, Tag der Deutschen Einheit.",
 "18": "Fußball: Vereine (auch Bundesliga), Stadien, Spitznamen von Nationalmannschaften, Turniere, Stars, Regeln. Deutscher Blick: Bundesliga, DFB-Pokal, WM 1954/1974/1990/2014, deutsche Spieler im Ausland. Kein Wissen, das nur ausländische Fans haben.",
 "19": "Sport: olympische Sommersportarten, Wintersport, Ausrüstung, Marathons, NBA, Fahrrad, Tennis. Deutscher Blick: Steffi Graf, Boris Becker, Dirk Nowitzki, Biathlon und Skispringen im Fernsehen, Berlin-Marathon, Tour de France.",
 "20": "Tiere: Flüsse und Seen, große Hunderassen, Katzen, Singvögel, Zootiere, große Meerestiere, Bienen. Deutscher Blick: heimische Tiere, Zoos (Berlin, Leipzig), Schäferhund, Tierdokus, Imkerei als Hobby.",
 "21": "Pflanzen: Nadelbäume, Teile eines Baums, Blumen, Frühblüher, Zimmerpflanzen, Feldfrüchte, Produkte aus Beeren und Nüssen. Deutscher Blick: deutscher Wald, Eiche, Rapsfelder, Spargel, Marmelade, Schrebergarten.",
 "22": "Wissenschaft: chemische Elemente, Gase, Himmelskörper, Raumfahrt, Einheiten, Erfindungen, Wetter. Deutscher Blick: Einstein, Röntgen, Gutenberg, Benz, Zuse, Alexander Gerst; Schulwissen.",
 "23": "Geschichte & Politik: Staatsformen, Epochen, Mittelalter und Burgen, Weltereignisse, internationale Organisationen, Philosophen, antike Stätten. Deutscher Blick: Mauerfall, Wiedervereinigung, Bundestag, Kaiserzeit, Römer am Limes, EU.",
 "24": "Literatur & Sprache: Weltautoren, Genres, Buchreihen, Romanfiguren, Stilmittel, romanische und slawische Sprachen. Deutscher Blick: Goethe, Schiller, Grimm, Kafka, Thomas Mann, Karl May, Deutschunterricht.",
 "01": "Geografie Deutschland: Städte an Rhein und Donau, Hansestädte, Nord- und Ostseeorte, Landeshauptstädte. Frage, was ein Deutscher kennt: Sehenswürdigkeiten, Vereine, Universitäten, Persönlichkeiten, Ereignisse, Produkte des Ortes.",
 "02": "Europa & Nachbarn: Hauptstädte, Mittelmeer- und griechische Inseln, Gebirge, Österreich, Schweiz, Polen. Deutscher Blick: Urlaubsziele der Deutschen (Mallorca, Kreta), Skiurlaub, bekannte Sehenswürdigkeiten, Geschichte aus dem Unterricht.",
 "03": "Verkehr: Bahn- und Bahnhofsbegriffe, bekannte europäische Bahnhöfe, Länderkennzeichen, Nahverkehr, Schiffe. Deutscher Blick: Deutsche Bahn, ICE, Deutschlandticket, Verspätung, Fähren, Titanic.",
 "04": "Natur: Alpenpässe, Berge, Gezeiten, Seen und Flüsse, Landschaften. Deutscher Blick: Zugspitze, Bodensee, Wattenmeer, Lüneburger Heide, Nationalparks, Wandern.",
 "05": "Reisen & Urlaub: Gepäck, Kulturbeutel, Elektronik, Urlaubsarten, Museen, Küsten, Hotelketten. Deutscher Blick: Pauschalreise, Camping, Kreuzfahrt, Museumsinsel, deutsche Flughäfen.",
 "06": "Werkzeug & Heimwerken: Handwerkzeug, Sägen, Elektrowerkzeuge, Baustoffe, Schrauben, Schutzausrüstung, Streichen und Tapezieren. Alltagswörter (Baumarkt, Akkuschrauber); frage, wofür das Werkzeug ist und wer es benutzt – keine Fachbeschreibungen.",
 "07": "Berufe: Bau, Krankenhaus, Lebensmittelhandwerk, Uniformen, Post, Handel, Film und Fernsehen. Berufsbezeichnungen wie in Deutschland üblich; frage, was die Person tut, wo und was sie trägt.",
 "08": "Haushalt, Küche & Garten: Geräte, Behälter, Gartengeräte, Möbel, Wäsche, Vorratsschrank, Soßen. Deutscher Alltag; frage, wofür es ist und wie man es benutzt.",
 "09": "Essen & Trinken: Teig und Gebäck, Käse, Fisch und Meeresfrüchte, Desserts, Gemüse, Spirituosen, Eis. Deutscher Blick: Brezel, Schwarzwälder Kirschtorte, Currywurst, regionale Spezialitäten; ausländisches Essen so, wie Deutsche es kennen."
};

const by = {};
for (const r of rows) (by[r.frage_code] ??= { frage: r.frage, grenzen: r.grenzen, a: [] }).a.push(r);
const codes = Object.keys(by).sort();
const plan = [];
let n = 0;
for (const fc of codes) {
  if (PILOT.includes(fc)) continue;
  const q = by[fc];
  const g = fc.slice(0, 2);
  const teile = Math.ceil(q.a.length / MAX);
  const groesse = Math.ceil(q.a.length / teile);
  // distraktori: ostala pitanja iste grupe (do 40 najpoznatijih po popisu)
  const pool = codes.filter((c) => c !== fc && c.slice(0, 2) === g).map((c) => ({ frage: by[c].frage, a: by[c].a.slice(0, 40) }));
  for (let i = 0; i < teile; i++) {
    const teil = q.a.slice(i * groesse, (i + 1) * groesse);
    n++;
    const id = `p_${String(n).padStart(3, '0')}`;
    const L = [];
    L.push(`# PACKET ${id} – question ${fc}${teile > 1 ? ` (part ${i + 1} of ${teile})` : ''}`);
    L.push(`Catalogue question (de-DE): ${q.frage}`);
    if (q.grenzen) L.push(`Limits of the question: ${q.grenzen}`);
    L.push(`Number of terms in this packet: ${teil.length} → the same number of duel questions.`);
    if (teile > 1) L.push(`Other parts of this question are handled in other packets; in this packet write questions only for the terms listed below.`);
    L.push('');
    L.push(`## TERMS (each is the CORRECT answer in exactly one duel question)`);
    L.push(`answer_code | name | aliases | popularity (pv)`);
    for (const a of teil) L.push(`${a.code} | ${a.name} | ${(a.aliase || []).join('; ')} | ${a.pv_monat}`);
    if (teile > 1) {
      L.push('');
      L.push(`## OTHER TERMS OF THE SAME QUESTION (also correct answers to the catalogue question – may be distractors only in fact questions, never in category questions)`);
      L.push(q.a.filter((a) => !teil.includes(a)).map((a) => a.name).join(' · '));
    }
    L.push('');
    L.push(`## GERMAN PERSPECTIVE (group ${g})`);
    L.push(GRUPPE[g]);
    L.push('');
    L.push(`## DISTRACTORS FOR CATEGORY QUESTIONS`);
    L.push(`A distractor must be CLEARLY outside the category of the catalogue question ("${q.frage}"). The lists below are other questions of the same group – they may overlap with this question: a name that also fits this question must NEVER be a distractor in a category question. You may also use other well-known terms of a neighbouring kind that certainly do not belong to the category.`);
    for (const p of pool) {
      L.push('');
      L.push(`- ${p.frage}: ${p.a.map((a) => a.name).join(' · ')}`);
    }
    fs.writeFileSync(`${D}/pakete/${id}.txt`, L.join('\n') + '\n', 'utf8');
    plan.push({ id, frage: fc, teil: i + 1, teile, codes: teil.map((a) => a.code) });
  }
}
fs.writeFileSync(`${D}/plan.json`, JSON.stringify(plan, null, 1), 'utf8');
console.log(plan.length, 'paketa,', plan.reduce((s, p) => s + p.codes.length, 0), 'pojmova');
