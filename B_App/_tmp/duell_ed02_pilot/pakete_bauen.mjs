// Pilot duel ed_02 hr-HR: iz baza.json (izvoz iz baze, samo čitanje) slaže pakete paket_<frage>.txt
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/_tmp/duell_ed02_pilot';
const txt = fs.readFileSync(`${D}/baza.json`, 'utf8');
const rows = JSON.parse(txt.slice(txt.indexOf('{'))).rows;
const by = {};
for (const r of rows) (by[r.frage_code] ??= { frage: r.frage, a: [] }).a.push(r);

const PAKETE = {
  '01.02.12': {
    pool: ['01.02.13', '01.04.13', '01.01.14', '01.03.18'],
    perspektiva: 'Hrvatski igrač dobro poznaje Dalmaciju: ljetovanja, otoci, znamenitosti (Dioklecijanova palača, Stradun, katedrala sv. Jakova), festivali i manifestacije (Sinjska alka), poznati ljudi iz tih mjesta, proizvodi (paški sir), sport (Hajduk), pjesme, serije i filmovi snimani ondje, trajektne veze, nacionalni parkovi (Krka, Kornati). Pitanja o činjenicama → distraktori su DRUGA dalmatinska mjesta.',
    hinweis: 'Za pitanja po kategoriji: gradovi i mjesta izvan Dalmacije (Istra, Kvarner, Slavonija, kontinentalna Hrvatska). Pazi na granične slučajeve (otoci Kvarnera, Lika, Pag) – takav distraktor mora biti JASNO izvan Dalmacije.',
  },
  '21.01.02': {
    pool: [],
    perspektiva: 'Hrvatski igrač: šume Gorskog kotara, Velebita i Like (jela, smreka, bukove i jelove šume), borove šume uz Jadran (alepski bor, pinija, crni bor), čempresi na dalmatinskim grobljima i uz crkve, borovica (klekovača, brinjevec), božićno drvce (jela, smreka), tisa, parkovi. Pitanja o činjenicama → distraktori su DRUGE četinjače.',
    hinweis: 'Za pitanja po kategoriji: poznata listopadna stabla i grmlje (hrast, bukva, lipa, breza, javor, kesten, topola, vrba, jasen, grab, maslina, smokva, platana …), a za teža pitanja biljke koje se lako zamijene s četinjačama (ginko). Mijenjaj distraktore.',
  },
  '13.02.06': {
    pool: ['13.02.01'],
    perspektiva: 'Hrvatski igrač: Andersenove bajke iz lektire, slikovnica i crtića (Mala sirena, Ružno pače, Snježna kraljica, Carevo novo ruho, Djevojčica sa šibicama); hrvatski naslovi i likovi (Kaj i Gerda, Palčica). Pitanja o činjenicama → distraktori su DRUGE Andersenove bajke (koje ne odgovaraju opisu).',
    hinweis: 'Za pitanja po kategoriji: bajke braće Grimm (popis dolje), Charlesa Perraulta, Oscara Wildea, Ivane Brlić-Mažuranić (Priče iz davnine, Čudnovate zgode šegrta Hlapića) i drugih autora – distraktor tada nikad nije Andersenova bajka.',
  },
  '18.02.05': {
    pool: ['18.02.06'],
    perspektiva: 'Hrvatski igrač prati engleski nogomet kroz HRVATSKE poveznice: hrvatski igrači i treneri u engleskim klubovima (npr. Modrić, Kovačić, Gvardiol, Lovren, Ćorluka, Kranjčar, Eduardo, Jelavić), utakmice engleskih klubova protiv Dinama, Hajduka, Rijeke ili Osijeka u Ligi prvaka, Europskoj ligi i Konferencijskoj ligi, finala i osvojeni naslovi Lige prvaka i Europske lige, legendarni stadioni (Old Trafford, Anfield, Wembley), poznati nadimci i derbiji. NE pitaj o stadionima malih klubova ni o detaljima koje znaju samo engleski navijači. Činjenicu o hrvatskom igraču ili utakmici napiši SAMO ako si potpuno siguran; inače pitanje po kategoriji ili regiji (London, Manchester, Liverpool, sjever Engleske). Pitanja o činjenicama → distraktori su DRUGI engleski klubovi.',
    hinweis: 'Za pitanja po kategoriji: klubovi iz Španjolske i Italije (popis dolje), Škotske (Celtic, Rangers …), Njemačke, Francuske, Nizozemske, Portugala, Hrvatske. NE koristi velške klubove u engleskom sustavu (Cardiff, Swansea, Wrexham, Newport) kao distraktore.',
  },
};

const pvTxt = (pv) => (pv == null ? '?' : String(pv));
for (const [fc, cfg] of Object.entries(PAKETE)) {
  const q = by[fc];
  const L = [];
  L.push(`# PAKET ${fc}`);
  L.push(`Pitanje Kataloga (hr-HR): ${q.frage}`);
  L.push(`Broj pojmova: ${q.a.length} → isto toliko duel pitanja.`);
  L.push('');
  L.push(`## POJMOVI (svaki je TOČAN odgovor u točno jednom duel pitanju)`);
  L.push(`šifra_odgovora | naziv | aliasi | posjećenost (pv)`);
  for (const a of q.a) L.push(`${a.code} | ${a.name} | ${(a.aliase || []).join('; ')} | ${pvTxt(a.pv_monat)}`);
  L.push('');
  L.push(`## HRVATSKA PERSPEKTIVA`);
  L.push(cfg.perspektiva);
  L.push('');
  L.push(`## DISTRAKTORI ZA PITANJA PO KATEGORIJI – UPUTA`);
  L.push(cfg.hinweis);
  for (const p of cfg.pool) {
    const pq = by[p];
    L.push('');
    L.push(`## POPIS ZA DISTRAKTORE: ${pq.frage}  (NISU točni odgovori za ovaj paket; ako se neki naziv nalazi i u POJMOVIMA, ne koristi ga kao distraktor)`);
    L.push(pq.a.map((a) => `${a.name} (${pvTxt(a.pv_monat)})`).join(' · '));
  }
  fs.writeFileSync(`${D}/paket_${fc}.txt`, L.join('\n') + '\n', 'utf8');
  console.log(fc, q.a.length, 'pojmova');
}
