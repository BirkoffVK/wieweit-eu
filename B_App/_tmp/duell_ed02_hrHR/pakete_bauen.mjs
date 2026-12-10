// Duel ed_02 hr-HR: iz baza.json (izvoz iz baze, samo čitanje, 9. 12. 2026) slaže pakete p_NNN.txt (≤ 60 pojmova)
// + plan.json (paket → pitanje, šifre, izlazna datoteka). Pilot pitanja (4) se preskaču – preuzimaju se iz ../duell_ed02_pilot/sonnet/.
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/_tmp/duell_ed02_hrHR';
const txt = fs.readFileSync(`${D}/baza.json`, 'utf8');
const rows = JSON.parse(txt.slice(txt.indexOf('{'))).rows;
const PILOT = ['01.02.12', '21.01.02', '13.02.06', '18.02.05'];
const MAX = 60;

const GRUPPE = {
  '01': 'Hrvatska geografija: gradovi, regije, rijeke, županije, obala. Hrvatski igrač ovo dobro zna – pitaj o znamenitostima, poznatim ljudima, sportu, festivalima, proizvodima i događajima vezanim uz mjesto.',
  '02': 'Susjedi i Europa: gradovi, otoci, planine, znamenitosti. Hrvatska poveznica: ljetovanja, putovanja, hrvatska dijaspora (Beč, Graz), nogometne utakmice, povijest (Austro-Ugarska), poznate građevine i događaji koje svi znaju.',
  '03': 'Promet i putovanja: kolodvor i vlak, glavni kolodvori, oznake zemalja na autima, javni prijevoz, brodovi. Hrvatska poveznica: HŽ, ZET tramvaji, Jadrolinija i trajekti, autoceste, oznake zemalja koje se vide na hrvatskim cestama ljeti.',
  '04': 'Priroda: Alpe, planinarenje, plima i oseka, nacionalni parkovi, oblici krajolika. Hrvatska poveznica: Velebit, Biokovo, Dinara, Plitvice, Krka, Kornati, krš, HGSS, planinarski domovi.',
  '05': 'Putovanja i odmor: prtljaga, toaletna torbica, elektronika, vrste odmora, muzeji, obale, hoteli. Hrvatska perspektiva: ljetovanje na moru, kampiranje, putovanje avionom iz Zagreba/Splita, poznati europski muzeji.',
  '06': 'Alat i gradilište: alati, pile, električni alati, materijal, vijci, zaštitna oprema, bojanje. Koristi hrvatske svakodnevne nazive (i kolokvijalne kao što ih ljudi stvarno govore) – pitaj čemu alat služi, kako izgleda, tko ga koristi.',
  '07': 'Zanimanja: gradilište, bolnica, obrt s hranom, uniforme, pošta, prodaja, TV i film. Hrvatski nazivi zanimanja kakvi se stvarno koriste u Hrvatskoj; pitaj što ta osoba radi, gdje radi, što nosi.',
  '08': 'Kućanstvo, kuhinja i vrt: kuhinjski uređaji, posude, vrtni alat, namještaj, pranje rublja, namirnice iz smočnice, umaci. Hrvatska kuhinja i dom – čemu služi, kako se koristi, s čime se jede.',
  '09': 'Hrana i piće: tijesto, sirevi, riba i plodovi mora, deserti, povrće, žestoka pića, sladoled. Hrvatska perspektiva: domaća jela i pića (paški sir, rakija, travarica, maraskino, fritule), jadranska riba; strana jela kako ih znaju Hrvati.',
  '10': 'Auto i tehnika: dijelovi karoserije, modeli VW-a, tekućine u autu, benzinska postaja, prometni znakovi, pribor za mobitel, pametni dom. Hrvatska perspektiva: tehnički pregled, INA i benzinske postaje, prometni znakovi kakvi su u Hrvatskoj.',
  '11': 'Zdravlje i tijelo: kućna ljekarnica, rane, kosti, šaka i stopalo, domaći lijekovi, bol, frizura. Hrvatska perspektiva: domaći lijekovi (čaj od kamilice, med, rakija za obloge), ljekarna, školsko znanje o tijelu.',
  '12': 'Odjeća i moda: zimska odjeća, hlače, haljine i suknje, šivanje, modni dodaci, luksuzne marke, radna odjeća. Hrvatska poveznica: kravata (hrvatski izum), hrvatski nazivi odjeće.',
  '13': 'Film, TV i bajke: detektivi, bajke braće Grimm i Andersena, Pixar/DreamWorks, filmski žanrovi, redatelji, crtane serije. Hrvatska perspektiva: sinkronizirani crtići i hrvatski naslovi, Zagrebačka škola crtanog filma, filmovi snimani u Hrvatskoj (Igra prijestolja, Mamma Mia 2), lektira.',
  '14': 'Glazba: instrumenti, glazbena teorija, žanrovi, latinoamerički plesovi, mjuzikli, klasična djela, jazz i soul. Hrvatska poveznica: tamburica, klapa, Dora/Eurovizija, hrvatski izvođači i skladatelji (Lisinski, 2Cellos), Ples sa zvijezdama.',
  '15': 'Škola i djetinjstvo: matematika, osobe u školi, pribor, društvene igre, igračke, isprike za kašnjenje, tinejdžerska soba. Hrvatski školski sustav (razrednik, pedagog, kontrolni, mala matura), igre iz hrvatskog djetinjstva.',
  '16': 'Digitalno: aplikacije, funkcije mobitela, messengeri, društvene mreže, konzole, dijelovi računala, online kupnja. Pitaj čemu služi, što se njime radi, tko ga je napravio – kako to zna prosječan korisnik u Hrvatskoj.',
  '17': 'Blagdani i običaji: božićni pokloni, začini za kuhano vino i kolače, sajam i kirvaj, znakovi proljeća, nacionalni blagdani, rođendan, Halloween. Hrvatska perspektiva: Advent u Zagrebu, fritule i paprenjaci, Dan državnosti, Uskrs i pisanice, proštenja.',
  '18': 'Nogomet: engleski, španjolski i talijanski klubovi, europski stadioni, nadimci reprezentacija, turniri, zvijezde, pravila. Hrvatska poveznica: hrvatski igrači i treneri u stranim klubovima (Modrić, Rakitić, Kovačić, Gvardiol, Perišić, Mandžukić, Šuker, Lovren …), utakmice Dinama, Hajduka, Rijeke i Osijeka protiv stranih klubova, Vatreni (Francuska 1998., Rusija 2018., Katar 2022.), Liga prvaka i Europska liga. Bez trivije za strane navijače.',
  '19': 'Sport: ljetni olimpijski sportovi, zimski sportovi, sportska oprema, maratoni, NBA, bicikl, tenis. Hrvatska poveznica: hrvatski olimpijci i prvaci (Kostelić, Sinković, Ivanišević, Čilić, Petrović, Kukoč, Vlašić, rukometaši, vaterpolisti), Wimbledon 2001., Sljeme.',
  '20': 'Životinje: rijeke i jezera, velike pasmine pasa, mačke, ptice pjevice, zoo, veliki morski stanovnici, pčele. Hrvatska poveznica: dalmatinac (pasmina iz Hrvatske), jadranske životinje (dupin, sredozemna medvjedica), zagrebački zoološki vrt, hrvatske rijeke, med i pčelarstvo.',
  '21': 'Biljke: četinjače, dijelovi stabla, cvijeće, lukovice, sobne biljke, ratarske kulture, proizvodi od bobica i orašastih plodova. Hrvatska perspektiva: Gorski kotar, Slavonija (kukuruz, pšenica, suncokret), lavanda na Hvaru, smokve i masline, pekmez, rakija od šljiva.',
  '22': 'Znanost: kemijski elementi, plinovi, nebeska tijela, svemir, mjerne jedinice, izumi, vrijeme. Hrvatska poveznica: Nikola Tesla (rođen u Smiljanu), Faust Vrančić (padobran), Slavoljub Penkala (kemijska olovka), Ivan Vučetić (daktiloskopija), Ruđer Bošković, bura i jugo; školsko znanje.',
  '23': 'Povijest i politika: oblici vladavine, povijesna razdoblja, srednji vijek, svjetski događaji, međunarodne organizacije, filozofi, antički gradovi. Hrvatska poveznica: hrvatski kraljevi, Dioklecijan, Salona, Narona, Pula (Arena), Domovinski rat, ulazak u EU i NATO, Marko Marulić.',
  '24': 'Književnost i jezik: svjetski pisci, književne vrste, serijali knjiga, književni likovi, stilska izražajna sredstva, romanski i slavenski jezici. Hrvatska perspektiva: školska lektira, hrvatski prijevodi naslova, hrvatski pisci (Marulić, Krleža, Ivana Brlić-Mažuranić), školsko gradivo hrvatskog jezika.',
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
    L.push(`# PAKET ${id} – pitanje ${fc}${teile > 1 ? ` (dio ${i + 1} od ${teile})` : ''}`);
    L.push(`Pitanje Kataloga (hr-HR): ${q.frage}`);
    if (q.grenzen) L.push(`Granice pitanja: ${q.grenzen}`);
    L.push(`Broj pojmova u ovom paketu: ${teil.length} → isto toliko duel pitanja.`);
    if (teile > 1) L.push(`Ostali dijelovi ovog pitanja obrađuju se u drugim paketima; u ovom paketu napiši pitanja samo za pojmove navedene dolje.`);
    L.push('');
    L.push(`## POJMOVI (svaki je TOČAN odgovor u točno jednom duel pitanju)`);
    L.push(`šifra_odgovora | naziv | aliasi | posjećenost (pv)`);
    for (const a of teil) L.push(`${a.code} | ${a.name} | ${(a.aliase || []).join('; ')} | ${a.pv_monat}`);
    if (teile > 1) {
      L.push('');
      L.push(`## OSTALI POJMOVI ISTOG PITANJA (također točni odgovori pitanja Kataloga – smiju biti distraktori samo u pitanjima o činjenici, nikad u pitanjima po kategoriji)`);
      L.push(q.a.filter((a) => !teil.includes(a)).map((a) => a.name).join(' · '));
    }
    L.push('');
    L.push(`## HRVATSKA PERSPEKTIVA (grupa ${g})`);
    L.push(GRUPPE[g]);
    L.push('');
    L.push(`## DISTRAKTORI ZA PITANJA PO KATEGORIJI`);
    L.push(`Distraktor mora biti JASNO izvan kategorije pitanja Kataloga ("${q.frage}"). Popisi dolje su druga pitanja iste grupe – mogu se preklapati s ovim pitanjem: naziv koji odgovara i ovom pitanju NIKAD ne koristi kao distraktor u pitanju po kategoriji. Smiješ koristiti i druge poznate pojmove iste vrste koji sigurno ne pripadaju kategoriji.`);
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
