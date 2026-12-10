// Duel ed_02 en-GB: iz baza.json (izvoz iz baze, samo čitanje, 9. 12. 2026) slaže pakete p_NNN.txt (≤ 60 pojmova)
// + plan.json (paket → pitanje, šifre, izlazna datoteka). Pilot pitanja (4) se preskaču – preuzimaju se iz ../duell_ed02_pilot/sonnet/.
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/_tmp/duell_ed02_enGB';
const txt = fs.readFileSync(`${D}/baza.json`, 'utf8');
const rows = JSON.parse(txt.slice(txt.indexOf('{'))).rows;
const PILOT = [];
const MAX = 60;

const GRUPPE = {
 "10": "Cars & tech: car body parts, VW models, car fluids, petrol stations, road signs, phone accessories, smart home. British angle: MOT, driving on the left, motorway services, UK road signs, Highway Code.",
 "11": "Health & body: medicine cabinet, wounds, bones, hand and foot, home remedies, pain, hairstyles. British angle: NHS, GP, A&E, Boots, Lemsip, school biology.",
 "12": "Clothing & fashion: winter clothes, trousers, dresses and skirts, sewing, accessories, luxury brands, workwear. British vocabulary (jumper, trainers, wellies, trousers not pants), Burberry, Savile Row.",
 "13": "Film, TV & fairy tales: detectives, Grimm and Andersen fairy tales, Pixar/DreamWorks, film genres, directors, animated series. British angle: Sherlock Holmes, Miss Marple, Poirot, Disney versions Brits know, British directors (Hitchcock, Nolan), Wallace & Gromit.",
 "14": "Music: instruments, music theory, genres, Latin dances, musicals, classical works, jazz and soul. British angle: The Beatles, Strictly Come Dancing, West End musicals, the Proms, Eurovision, brass bands.",
 "15": "School & childhood: maths topics, people at school, stationery, party games, toys, excuses, teenage bedroom. British school system (Year 7, GCSEs, head teacher, dinner lady, form tutor), British childhood games.",
 "16": "Digital: apps, phone features, messaging, social media, games consoles, computer parts, online shopping. Ask what it does, who made it – as an average UK user knows it.",
 "17": "Holidays & customs: Christmas presents, mulled wine and Christmas baking spices, funfairs, signs of spring, national holidays, birthdays, Halloween. British angle: Christmas crackers, mince pies, Bonfire Night, bank holidays, Pancake Day.",
 "18": "Football: English, Spanish and Italian clubs, European stadiums, national team nicknames, tournaments, stars, rules. British angle: Premier League, FA Cup, Wembley, Three Lions, England 1966, British players abroad (Bellingham, Kane, Beckham). No trivia only foreign fans know.",
 "19": "Sport: Olympic summer sports, winter sports, equipment, marathons, NBA, bicycles, tennis. British angle: London 2012, Team GB, Wimbledon, Andy Murray, London Marathon, Tour de France with British riders, cricket and rugby as comparison.",
 "20": "Animals: rivers and lakes, large dog breeds, cats, songbirds, zoo animals, large sea creatures, bees. British angle: robins, hedgehogs, otters, London Zoo, RSPB, David Attenborough documentaries.",
 "21": "Plants: conifers, parts of a tree, flowers, spring bulbs, houseplants, field crops, products from berries and nuts. British angle: bluebells, daffodils (Wales), oak, Chelsea Flower Show, jam, oilseed rape fields.",
 "22": "Science: chemical elements, gases, celestial bodies, spaceflight, units, inventions, weather. British angle: Isaac Newton, Darwin, Stephen Hawking, Tim Berners-Lee, imperial vs metric, British weather; school science.",
 "23": "History & politics: forms of government, historical eras, Middle Ages and castles, world events, international organisations, philosophers, ancient sites. British angle: Magna Carta, 1066, Tudors, Hadrian's Wall, Stonehenge, the monarchy, Parliament, Brexit, NATO.",
 "24": "Literature & language: world authors, genres, book series, fictional characters, stylistic devices, Romance and Slavic languages. British angle: Shakespeare, Dickens, Austen, Harry Potter, Tolkien, Roald Dahl, GCSE English Literature.",
 "01": "British geography: towns on the Thames, Scottish towns, cathedral cities, coastal towns, plus Rhine/Danube cities. Ask what a Brit knows: landmarks, football clubs, universities, famous people, events, products linked to the place.",
 "02": "Europe & neighbours: capitals, Mediterranean and Greek islands, mountain ranges, Austria, Switzerland, Poland. British angle: package holidays, stag/hen weekends, ski trips, Eurostar, famous sights, history Brits learn at school.",
 "03": "Transport: railway and station terms, famous European stations, vehicle country codes, public transport, ships. British angle: National Rail, the Tube, Railcards, St Pancras, black cabs, ferries across the Channel, Titanic.",
 "04": "Nature: Alpine passes, mountains, tides, UK lakes and rivers, landscapes. British angle: Lake District, Loch Ness, Snowdonia, Ben Nevis, the Thames and Severn, national parks, coastal walks.",
 "05": "Travel & holidays: luggage, toiletries, electronics, types of holiday, museums, coasts, hotel chains. British angle: holidays in Spain, Center Parcs, caravans, British Museum, Premier Inn, airports like Heathrow and Gatwick.",
 "06": "Tools & DIY: hand tools, saws, power tools, materials, screws, safety gear, painting. Use everyday British DIY words (B&Q, spanner, Stanley knife); ask what the tool is for and who uses it.",
 "07": "Jobs: construction, hospital, food trades, uniforms, post, retail, TV and film. British job titles as used in the UK (NHS nurse, GP, postie, bin man, lollipop lady); ask what the person does, where, what they wear.",
 "08": "Home, kitchen & garden: appliances, containers, garden tools, furniture, laundry, store cupboard staples, sauces. British home life (kettle, airing cupboard, HP Sauce, Marmite); ask what it is for and how it is used.",
 "09": "Food & drink: pastry and dough, cheeses, fish and seafood, desserts, vegetables, spirits, ice cream. British angle: fish and chips, Cheddar and Stilton, sticky toffee pudding, Scotch whisky, gin; foreign food as Brits know it."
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
    L.push(`Catalogue question (en-GB): ${q.frage}`);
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
    L.push(`## BRITISH PERSPECTIVE (group ${g})`);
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
