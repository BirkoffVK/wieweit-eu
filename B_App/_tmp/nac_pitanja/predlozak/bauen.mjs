// 87-11 nacionalna pitanja iz HR predloška (14. 12. 2026): sirovo.json → Claudeovi ispravci → <k>/final.json + Sonnet ulazi; nakon Sonneta: spoji + SQL.
//   node bauen.mjs final <k>      – final.json + produljenje/ulaz/1..6.txt
//   node bauen.mjs sql <k>        – spoji produljenje/izlaz → SQL u migrations/
import fs from "node:fs";

const [, , korak, k] = process.argv;
const ZEMLJA = { sr: { zg: "sr-RS", iso: "RS", jez: "sr" }, bs: { zg: "bs-BA", iso: "BA", jez: "bs" }, de: { zg: "de-DE", iso: "DE", jez: "de" }, at: { zg: "de-AT", iso: "AT", jez: "at" }, gb: { zg: "en-GB", iso: "GB", jez: "en" }, ch: { zg: "de-CH", iso: "CH", jez: "chd" }, us: { zg: "en-US", iso: "US", jez: "us" }, au: { zg: "en-AU", iso: "AU", jez: "au" }, fr: { zg: "fr-FR", iso: "FR", jez: "fr" }, it: { zg: "it-IT", iso: "IT", jez: "it" }, ca: { zg: "en-CA", iso: "CA", jez: "cae" }, sl: { zg: "sl-SI", iso: "SI", jez: "sl" }, mk: { zg: "mk-MK", iso: "MK", jez: "mk" }, xk: { zg: "sq-XK", iso: "XK", jez: "sq" }, bg: { zg: "bg-BG", iso: "BG", jez: "bg" }, cz: { zg: "cs-CZ", iso: "CZ", jez: "cs" }, dk: { zg: "da-DK", iso: "DK", jez: "da" }, gr: { zg: "el-GR", iso: "GR", jez: "el" }, es: { zg: "es-ES", iso: "ES", jez: "es" }, fi: { zg: "fi-FI", iso: "FI", jez: "fi" }, hu: { zg: "hu-HU", iso: "HU", jez: "hu" }, is: { zg: "is-IS", iso: "IS", jez: "is" }, no: { zg: "nb-NO", iso: "NO", jez: "nb" }, nl: { zg: "nl-NL", iso: "NL", jez: "nl" }, pl: { zg: "pl-PL", iso: "PL", jez: "pl" }, pt: { zg: "pt-PT", iso: "PT", jez: "pt" }, ro: { zg: "ro-RO", iso: "RO", jez: "ro" }, sk: { zg: "sk-SK", iso: "SK", jez: "sk" }, se: { zg: "sv-SE", iso: "SE", jez: "sv" }, tr: { zg: "tr-TR", iso: "TR", jez: "tr" }, ua: { zg: "uk-UA", iso: "UA", jez: "uk" }, ie: { zg: "en-IE", iso: "IE", jez: "en" }, be: { zg: "nl-BE", iso: "BE", jez: "nl" }, lu: { zg: "lb-LU", iso: "LU", jez: "lb" }, ee: { zg: "et-EE", iso: "EE", jez: "et" }, lv: { zg: "lv-LV", iso: "LV", jez: "lv" }, lt: { zg: "lt-LT", iso: "LT", jez: "lt" }, al: { zg: "sq-AL", iso: "AL", jez: "sq" }, md: { zg: "ro-MD", iso: "MD", jez: "ro" }, me: { zg: "sr-ME", iso: "ME", jez: "sr" }, mt: { zg: "en-MT", iso: "MT", jez: "en" }, ge: { zg: "ka-GE", iso: "GE", jez: "ka" }, am: { zg: "hy-AM", iso: "AM", jez: "hy" }, az: { zg: "az-AZ", iso: "AZ", jez: "az" } }[k];
const PV = { 5: 100000, 4: 30000, 3: 8000, 2: 2000, 1: 400 };
const DANAS = "2026-12-14";
const a = (n, b = 3, al = "") => ({ n, al, b, j: false });
const norm = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d").replace(/[^\p{L}\p{N}]/gu, "");

function ispravci(Q) {
  const nadji = (t) => { const q = Q.find((x) => x && x.frage.includes(t)); if (!q) throw new Error(`${k}: nema „${t}“`); return q; };
  const van = (q, ...i) => { q.a = q.a.filter((x) => !i.includes(x.n)); };
  const dodaj = (q, ...nova) => { for (const x of nova) if (!q.a.some((y) => norm(y.n) === norm(x.n))) q.a.push(x); };
  const novo = (pod, frage, gr, ...odg) => Q.push({ pod, frage, gr, a: odg });
  const bez = (i) => i.forEach((n) => (Q[n] = null));
  if (k === "sr") {
    bez([157, 133]);
    let q = nadji("dečju knjigu"); van(q, "Đulići", "Gorki plodovi"); dodaj(q, a("Ježeva kućica", 4), a("Doživljaji mačka Toše", 3), a("Hajduci", 3));
    van(nadji("nakon 1945"), "Dejtonski sporazum");
    q = nadji("okolini Beograda"); van(q, "Ruma"); dodaj(q, a("Obrenovac", 4), a("Lazarevac", 4), a("Mladenovac", 4), a("Grocka", 3), a("Pančevo", 4));
    dodaj(nadji("olimpijskom medaljom"), a("Milica Mandić", 3), a("Ivana Španović", 3), a("Tijana Bogdanović", 3));
    dodaj(nadji("mineralnu vodu"), a("Rosa", 4), a("Prolom voda", 3), a("Heba", 3));
    dodaj(nadji("vladara, kneza"), a("Stefan Nemanja", 5), a("Car Dušan", 5, "Dušan Silni"), a("Knez Lazar", 5));
    dodaj(nadji("političku stranku"), a("SNS", 5, "Srpska napredna stranka"), a("SPS", 5, "Socijalistička partija Srbije"), a("DS", 4, "Demokratska stranka"), a("SRS", 4, "Srpska radikalna stranka"));
    dodaj(nadji("adu ili rečno ostrvo"), a("Veliko ratno ostrvo", 3));
    dodaj(nadji("svi pevaju na svadbi"), a("Tamo daleko", 4), a("Ajde Jano", 3));
  } else if (k === "bs") {
    bez([102, 137, 138, 40, 69, 122, 132]);
    const q = nadji("kanton ili distrikt"); q.frage = "Navedi entitet, kanton ili distrikt u BiH."; q.gr = "Entiteti, kantoni Federacije BiH i Brčko distrikt.";
    dodaj(q, a("Republika Srpska", 5, "RS"), a("Federacija BiH", 5, "FBiH; Federacija Bosne i Hercegovine"), a("Brčko distrikt", 4, "Brčko"));
    van(nadji("19. stoljeća"), "Smail-aga Čengić");
    dodaj(nadji("bosanskohercegovačko pivo"), a("Nektar", 4), a("Preminger", 3), a("Tuzlansko", 3, "Tuzlansko pivo"));
    dodaj(nadji("bosanski sir"), a("Travnički sir", 4, "travnicki"), a("Vlašićki sir", 3), a("Sir iz mijeha", 3, "mješinski sir"));
    dodaj(nadji("mineralnu vodu"), a("Sarajevski kiseljak", 3, "Kiseljak"));
    dodaj(nadji("tradicijskom obrtu"), a("Konjic", 3));
    novo("18.05", "Navedi navijačku grupu iz BiH.", "Navijačke grupe klubova iz BiH.", a("Horde zla", 5), a("Manijaci", 4), a("Red Army", 4), a("Lešinari", 3, "Lesinari"));
    novo("20.02", "Navedi pasminu psa koja je nastala u BiH.", "Pasmine iz BiH; strane pasmine se ne računaju.", a("Tornjak", 4, "bosanskohercegovačko-hrvatski pastirski pas"), a("Barak", 3, "bosanski oštrodlaki gonič"));
    novo("16.01", "Navedi supermarket ili trgovački lanac u BiH.", "Trgovački lanci u kojima ljudi u BiH kupuju hranu.", a("Bingo", 5), a("Konzum", 4), a("Amko komerc", 3, "Amko"));
    novo("01.05", "Navedi banju ili mjesto s termalnim izvorima u BiH.", "Banje, toplice i termalna kupališta u BiH.", a("Ilidža", 5), a("Fojnica", 4), a("Kiseljak", 3), a("Banja Vrućica", 3, "Vrućica; Teslić"), a("Olovo", 3));
    novo("13.06", "Navedi bosanskohercegovačku TV seriju.", "Igrane i humoristične serije iz BiH.", a("Lud, zbunjen, normalan", 5), a("Složna braća", 4), a("Top lista nadrealista", 4), a("Viza za budućnost", 4));
  } else if (k === "at") {
    const GR = [
      "Städte in Österreich an der Donau; Donaustädte in anderen Ländern (z. B. Bratislava, Budapest) zählen nicht.",
      "Eine Stadt in Österreich, deren Burg oder Stadtmauer ihr bekanntestes Merkmal ist; die Burg allein ohne Stadt zählt nicht.",
      "Historische oder geografische Regionen und Landschaften in Österreich; Bundesländer und Städte zählen nicht.",
      "Seen in Österreich, in denen man baden kann; Schwimmbäder, Flüsse und Seen anderer Länder zählen nicht.",
      "Wiener Gemeindebezirke und bekannte Viertel in Wien; Wien selbst und Orte im Umland (z. B. Klosterneuburg) zählen nicht.",
      "Die neun österreichischen Bundesländer einschließlich Wien; Bezirke, Gemeinden und Länder anderer Staaten zählen nicht.",
      "Städte in Österreich mit Stadtrecht; Gemeinden, Märkte und Städte anderer Länder zählen nicht.",
      "Flüsse, die durch Österreich fließen; Bäche und Flüsse anderer Länder zählen nicht.",
      "Ein Land, in dem viele Österreicherinnen und Österreicher oder Menschen österreichischer Herkunft leben; Österreich zählt nicht.",
      "Eine Stadt in Österreich an oder mit Anschluss an eine Autobahn; Orte nur an Bundesstraßen zählen nicht.",
      "Bahnhöfe und Haltestellen in Österreich; Bahnhöfe anderer Länder und Busbahnhöfe zählen nicht.",
      "Unternehmen, die in Österreich Personen oder Güter befördern (Bahn, Bus, Straßenbahn, Flugzeug, Schiff); Taxis zählen nicht.",
      "Seen in Österreich, auch der Neusiedler See; Teiche und Seen anderer Länder zählen nicht.",
      "Berggipfel in Österreich; Gipfel anderer Länder (z. B. Zugspitze) und ganze Gebirgsketten zählen nicht.",
      "Mittelgebirge und niedrigere Gebirgszüge in Österreich; Gebirge anderer Länder zählen nicht.",
      "Nationalparks und Naturparks in Österreich; Schutzgebiete anderer Länder und Stadtparks zählen nicht.",
      "Wasserfälle in Österreich; Brunnen und Wasserfälle anderer Länder zählen nicht.",
      "Festivals und Veranstaltungen in Österreich; Messen und Veranstaltungen anderer Länder zählen nicht.",
      "Bauwerke, Schlösser, Burgen, Parks und Naturdenkmäler in Österreich; Sehenswürdigkeiten anderer Länder zählen nicht.",
      "Öffentliche Dienste und Organisationen in Österreich für Sicherheit, Rettung und Notfälle; Gemeindeämter und Schulen zählen nicht.",
      "Banken und staatliche Finanzinstitutionen in Österreich; Versicherungen zählen nicht.",
      "Küchenkräuter der österreichischen Küche; fertige Gewürzmischungen zählen nicht.",
      "Brot und Gebäck, das man in Österreich beim Bäcker kauft; Mehlspeisen und Kuchen zählen nicht.",
      "Würste und Selchwaren aus Österreich; Konserven und Fertiggerichte zählen nicht.",
      "Traditionelle österreichische Speisen und Mehlspeisen aus Teig; Brot und Suppen zählen nicht.",
    ];
    GR.forEach((g, i) => { if (Q[i]) Q[i].gr = g; });
    bez([94]);
    dodaj(nadji("Bundeskanzler seit 1990"), a("Christian Stocker", 4), a("Karl Nehammer", 4));
    novo("19.04", "Nenne eine österreichische Leichtathletin.", "Leichtathletinnen, die für Österreich gestartet sind.", a("Ivona Dadic", 4), a("Verena Preiner", 3, "Verena Mayr"), a("Victoria Hudson", 3));
  } else if (k === "de") {
    bez([99, 145]);
    dodaj(nadji("seit der Wiedervereinigung"), a("Friedrich Merz", 5, "Merz"), a("Frank-Walter Steinmeier", 4, "Steinmeier"));
  } else if (k === "gb") {
    const GR = [
      "Towns and cities on the River Thames (London counts); places on other rivers do not count.",
      "A town or city whose castle or walls are its best-known feature; the castle alone without the town does not count.",
      "A historic or geographic region, area or valley in Britain that is not a country or county; the Highlands and the Lake District do not count.",
      "A seaside resort or well-known beach in the UK; ports without a resort and unnamed beaches do not count.",
      "An official borough or well-known area within London; London itself and places outside Greater London do not count.",
      "A town or city in the UK on the coast or on an island; inland towns do not count.",
      "A historic or ceremonial county of England, Wales, Scotland or Northern Ireland; cities and unitary authorities without a county name do not count.",
      "A place with official city status in the UK, including Wales, Scotland and Northern Ireland; towns without city status do not count.",
      "An island belonging to the UK, inhabited or not; the Isle of Man, Jersey and Guernsey do not count.",
      "A river flowing through the UK; streams and rivers of other countries do not count.",
      "A country outside the UK where tens of thousands of Britons live; the UK itself does not count.",
      "A town or city in the UK on or next to a motorway (with a junction); places reached only by A-roads do not count.",
      "A railway station in the UK; Underground stations and bus stations do not count.",
      "A company carrying passengers or freight in the UK (rail, bus, air, ferry); taxis do not count.",
      "A sea, river or ferry port in the UK; marinas and anchorages do not count.",
      "A natural lake in the UK, including lochs and loughs; reservoirs and lakes of other countries do not count.",
      "A named peak in the UK; whole mountain ranges and peaks in other countries do not count.",
      "A UK island linked by a bridge or causeway to the mainland or another island; islands reached only by ferry do not count.",
      "A named range of hills, moors or uplands in the UK; single peaks and ranges in other countries do not count.",
      "A national park, Area of Outstanding Natural Beauty or national nature reserve in the UK; city parks do not count.",
      "A waterfall in the UK; fountains and waterfalls in other countries do not count.",
      "A festival, carnival or major annual event in the UK; single concerts and matches do not count.",
      "A building, castle, monument or natural site in the UK; landmarks in other countries do not count.",
      "A public or charitable emergency or rescue service in the UK; councils and schools do not count.",
      "A bank or state financial institution operating in the UK, including Scottish and Northern Irish banks; insurers do not count.",
    ];
    GR.forEach((g, i) => { if (Q[i]) Q[i].gr = g; });
    bez([95, 46, 145, 30, 48]);
    dodaj(nadji("Prime Minister from 1990"), a("Keir Starmer", 5, "Starmer"), a("Rishi Sunak", 5, "Sunak"), a("Liz Truss", 4, "Truss"));
  } else if (k === "ch") {
    bez([86, 134, 82, 87, 117]);
    dodaj(nadji("bei Hochzeiten"), a("Ewigi Liebi", 4), a("Alperose", 4));
    dodaj(nadji("Eurovision Song Contest"), a("Céline Dion", 4, "Celine Dion"), a("Luca Hänni", 3, "Luca Haenni"));
    novo("13.06", "Nenne eine Schweizer Fernsehserie.", "Serien aus Schweizer Produktion (alle Landesteile); ausländische Serien zählen nicht.", a("Der Bestatter", 4), a("Lüthi und Blanc", 4), a("Fascht e Familie", 4), a("Wilder", 3), a("Tschugger", 3));
    novo("13.02", "Nenne eine Schweizer Trickfilm- oder Comicfigur.", "Figuren aus Schweizer Trickfilmen, Kindersendungen oder Comics.", a("Pingu", 5), a("Globi", 5));
  } else if (k === "us") {
    bez([144, 45, 95, 84, 97, 29]);
    dodaj(nadji("president who held office in 1990"), a("Donald Trump", 5, "Trump"), a("Joe Biden", 5, "Biden"), a("George H. W. Bush", 4, "George Bush"));
  } else if (k === "au") {
    bez([141, 45, 93, 79, 70, 82, 89, 92, 65]);
    dodaj(nadji("Australian bridge"), a("Story Bridge", 3), a("West Gate Bridge", 3), a("Tasman Bridge", 3), a("Anzac Bridge", 3), a("Bolte Bridge", 2));
    dodaj(nadji("cartoon or cartoon character"), a("Bluey", 5), a("Bingo", 4));
    dodaj(nadji("represented Australia at Eurovision"), a("Jessica Mauboy", 3), a("Kate Miller-Heidke", 3), a("Voyager", 3), a("Isaiah", 2, "Isaiah Firebrace"), a("Montaigne", 2), a("Sheldon Riley", 2));
    dodaj(nadji("Prime Minister from 1990"), a("Anthony Albanese", 5, "Albanese; Albo"), a("Scott Morrison", 4, "ScoMo"), a("Malcolm Turnbull", 4), a("Tony Abbott", 4), a("Julia Gillard", 4), a("Kevin Rudd", 4));
  } else if (k === "fr") {
    bez([98, 137, 60, 74, 86, 94, 105]);
    dodaj(nadji("président de la République ou un Premier ministre"), a("Emmanuel Macron", 5, "Macron"), a("Édouard Philippe", 4, "Edouard Philippe"), a("Jean Castex", 4),
      a("Élisabeth Borne", 4, "Elisabeth Borne"), a("Gabriel Attal", 4), a("Michel Barnier", 4), a("François Bayrou", 4, "Francois Bayrou"), a("Sébastien Lecornu", 3, "Sebastien Lecornu"),
      a("Lionel Jospin", 4), a("Dominique de Villepin", 3), a("François Fillon", 4, "Francois Fillon"), a("Manuel Valls", 4));
  } else if (k === "it") {
    bez([75, 99, 106, 61, 87]);
    dodaj(nadji("presidente della Repubblica o un presidente del Consiglio"), a("Mario Draghi", 5, "Draghi"), a("Giuseppe Conte", 4, "Conte"), a("Matteo Renzi", 4, "Renzi"),
      a("Paolo Gentiloni", 3), a("Enrico Letta", 3), a("Mario Monti", 4), a("Romano Prodi", 4, "Prodi"), a("Massimo D'Alema", 3, "D'Alema"), a("Giorgio Napolitano", 4, "Napolitano"),
      a("Carlo Azeglio Ciampi", 3, "Ciampi"), a("Oscar Luigi Scalfaro", 3, "Scalfaro"), a("Giuliano Amato", 3), a("Lamberto Dini", 2), a("Giorgia Meloni", 5, "Meloni"));
  } else if (k === "sl") {
    bez([70, 71, 88, 94, 83, 80]);
    van(nadji("ljudski ples"), "Kolo");
    van(nadji("slovenskim ljudskim imenom"), "Kozorog");
    dodaj(nadji("predsednika države ali predsednika vlade"), a("Anton Rop", 3), a("Andrej Bajuk", 3), a("Janez Janša", 5, "Janša"));
  } else if (k === "mk") {
    const T = {
      8: ["Наведи град во Северна Македонија низ кој или покрај кој минува автопат.", "Се брои град во Северна Македонија на автопат или покрај него (со излез); градови до кои се стигнува само по регионален пат не се бројат."],
      12: ["Наведи планина или планински венец во Северна Македонија.", null],
      16: ["Наведи служба во Северна Македонија што ги штити луѓето и имотот или дава итна помош.", null],
      27: [null, "Се брои секој македонски изведувач или бенд од која било епоха; странски изведувачи не се бројат."],
      28: [null, "Инструменти од македонската народна музика; модерни инструменти (гитара, пијано …) не се бројат."],
      42: [null, "Се бројат периоди и државни творби на македонско тло; периоди од светската историја без македонска врска не се бројат."],
      44: [null, "Се бројат цареви, владетели и војсководци од македонската историја; политичари по 1990 година не се бројат."],
      51: [null, "Се бројат животни од познати македонски поговорки и изреки; ликови од бајки и цртани филмови не се бројат."],
      69: [null, "Се бројат предмети од македонското основно училиште чии називи се специфични за Македонија; општи предмети како математика или англиски јазик не."],
      72: [null, "Се бројат обичаи, игри и обреди; јадења и слатки не."],
      74: [null, "Се бројат делови од традиционалната македонска носија; современа облека не."],
      79: ["Наведи див плод или бобинка што во Северна Македонија расте во шума или на жива ограда.", "Се брои див плод или бобинка со македонски народен назив; одгледувано овошје не се брои."],
      80: ["Наведи македонска фармацевтска или хемиска компанија.", "Компании со седиште во Северна Македонија што произведуваат лекови или хемикалии; странски компании и аптеки не се бројат."],
      81: ["Наведи претседател на државата или премиер на Северна Македонија од осамостојувањето во 1991 година.", "Претседатели на државата и премиери од 1991 година; министри и претседатели на Собранието не се бројат."],
      82: ["Наведи македонски политичар, револуционер или државник од 19 век.", "Македонски политичари и револуционери што дејствувале во 19 век (до Илинденското востание); османски валии и паши не се бројат."],
      83: ["Наведи македонски збор што на српски или хрватски се кажува поинаку.", "Македонски збор што на српски или хрватски гласи поинаку; исти зборови не се бројат."],
      84: ["Наведи улица или плоштад во центарот на Скопје.", "Улици и плоштади во потесниот центар на Скопје; населби и општини не се бројат."],
      85: ["Наведи македонски аеродром со редовни летови.", "Аеродроми во Северна Македонија со редовни патнички летови; спортски аеродроми не се бројат."],
      86: ["Наведи ознака на македонските регистарски таблички (на пример SK).", "Денешни ознаки на градовите на македонските регистарски таблички; странски ознаки не се бројат."],
      88: ["Наведи музеј или галерија во Северна Македонија.", "Музеи и галерии во Северна Македонија."],
      89: ["Наведи позната црква, манастир или светилиште во Северна Македонија.", "Цркви, манастири и светилишта во Северна Македонија."],
      90: ["Наведи голема македонска компанија.", "Компании со седиште во Северна Македонија, денешни или поранешни."],
      91: ["Наведи мобилен или телекомуникациски оператор во Северна Македонија.", "Денешни и поранешни мобилни и телекомуникациски оператори во Северна Македонија и нивните марки."],
      93: ["Наведи професионален театар во Северна Македонија.", "Професионални театри во Северна Македонија."],
      94: [null, "Производи од македонски производители или традиционални слатки во Северна Македонија."],
      100: ["Наведи македонски весник или списание.", "Дневни и неделни весници и списанија од Македонија, денешни или поранешни."],
      101: [null, "Кошаркарски клубови од Македонија, денешни или поранешни."],
      102: [null, "Речни и езерски риби од Македонија; морски риби не се бројат."],
      103: [null, "Зборови од турско потекло што секојдневно се користат во македонскиот јазик."],
    };
    for (const [i, [f, g]] of Object.entries(T)) { if (f) Q[i].frage = f; if (g) Q[i].gr = g; }
    van(Q[19], "Бурек", "Пита");
    dodaj(Q[32], a("Илинден", 5), a("Ден на независноста", 4), a("Свети Кирил и Методиј", 4, "Кирил и Методиј"), a("Рамазан Бајрам", 4, "Рамазан бајрам"));
    dodaj(Q[81], a("Гордана Сиљановска-Давкова", 4, "Сиљановска"), a("Христијан Мицкоски", 5, "Мицкоски"), a("Владо Бучковски", 3), a("Хари Костов", 2), a("Емил Димитриев", 2), a("Оливер Спасовски", 2), a("Талат Џафери", 2));
    bez([54, 55, 65, 73, 75, 76, 77, 78, 87, 92, 97, 98, 99, 104]);
  } else if (k === "xk") {
    van(Q[10], "Goleš", "Čičavica"); dodaj(Q[10], a("Golesh", 3), a("Qyqavica", 3));
    Q[17].a.forEach((x) => { if (x.n === "Sudžuk") { x.n = "Suxhuk"; x.al = "sucuk; sudzuk"; } });
    Q[71].a.forEach((x) => { if (x.n === "Pastrmka") { x.n = "Troftë"; x.al = "trofte; pastërmkë"; } });
    van(Q[20], "Rahoveci"); dodaj(Q[20], a("Smederevka", 3), a("Prokupac", 2));
    dodaj(Q[24], a("Dua Lipa", 5), a("Dafina Zeqiri", 4), a("Nora Istrefi", 4));
    dodaj(Q[31], a("Vedat Muriqi", 5, "Muriqi"), a("Edon Zhegrova", 4, "Zhegrova"), a("Florent Hadergjonaj", 3));
    dodaj(Q[27], a("Viti i Ri", 5), a("Dita e Pavarësisë", 5, "Dita e Pavaresise; 17 shkurti"), a("Krishtlindjet", 4, "Krishtlindja"), a("Pashkët", 4, "Pashket"), a("Dita e Kushtetutës", 3, "Dita e Kushtetutes"), a("Dita Ndërkombëtare e Punës", 3, "1 Maji"));
    bez([42, 68, 72]);
    novo("23.01", "Përmend një president ose kryeministër të Kosovës.", "Presidentë dhe kryeministra të Kosovës që nga viti 1990; ministrat nuk numërohen.",
      a("Ibrahim Rugova", 5, "Rugova"), a("Fatmir Sejdiu", 3), a("Atifete Jahjaga", 4, "Jahjaga"), a("Hashim Thaçi", 5, "Thaci; Thaçi"), a("Vjosa Osmani", 5, "Osmani"), a("Albin Kurti", 5, "Kurti"),
      a("Ramush Haradinaj", 5, "Haradinaj"), a("Isa Mustafa", 4), a("Avdullah Hoti", 3), a("Bajram Rexhepi", 3), a("Agim Çeku", 3, "Agim Ceku"));
    novo("24.01", "Përmend një shkrimtar ose poet nga Kosova.", "Shkrimtarë dhe poetë nga Kosova; autorët nga Shqipëria nuk numërohen.",
      a("Ali Podrimja", 4), a("Rexhep Qosja", 4), a("Azem Shkreli", 4), a("Esad Mekuli", 3), a("Anton Pashku", 3), a("Adem Demaçi", 3, "Adem Demaci"));
    novo("19.06", "Përmend një sportist nga Kosova që ka fituar medalje olimpike.", "Sportistë që kanë fituar medalje olimpike për Kosovën.",
      a("Majlinda Kelmendi", 5, "Kelmendi"), a("Distria Krasniqi", 4), a("Nora Gjakova", 4), a("Laura Fazliu", 3));
  } else if (k === "ca") {
    bez([88, 123, 132, 117, 47, 24, 30, 43, 44]);
    dodaj(nadji("prime minister who was in office"), a("Mark Carney", 5, "Carney"), a("Brian Mulroney", 4, "Mulroney"), a("Kim Campbell", 3), a("Paul Martin", 4));
  }
  return Q.filter(Boolean);
}

function final() {
  let sirovo = fs.readFileSync(`${k}/sirovo.json`, "utf8");
  if (k === "ch") sirovo = sirovo.replace(/ß/g, "ss"); // švicarski pravopis
  const Q = ispravci(JSON.parse(sirovo));
  for (const x of Q) {  // rakete: točno 2 (gdje ≥ 2 odgovora)
    if (x.a.filter((y) => y.j).length === 2 || x.a.length < 2) continue;
    x.a.forEach((y) => (y.j = false));
    [...x.a].reverse().sort((p, r) => Math.abs(p.b - 3) - Math.abs(r.b - 3)).slice(0, 2).forEach((y) => (y.j = true));
  }
  const po = {};
  const out = Q.map((x) => {
    po[x.pod] = (po[x.pod] ?? 0) + 1;
    const code = `${x.pod}.${ZEMLJA.iso}${String(po[x.pod]).padStart(2, "0")}`;
    const top = x.a.map((y) => y.b).sort((p, r) => r - p).slice(0, 5);
    return { code, gruppe: x.pod.slice(0, 2), untergruppe: x.pod, frage: x.frage, grenzen: x.gr ?? "",
      leichtigkeit: Math.max(1, Math.min(10, Math.round((2 * top.reduce((s, v) => s + v, 0)) / Math.max(top.length, 1)))),
      antworten: x.a.map((y, i) => ({ nr: String(i + 1).padStart(3, "0"), name: y.n.slice(0, 200),
        aliase: (y.al ?? "").split(";").map((s) => s.trim()).filter((s) => s && norm(s) !== norm(y.n)), pv: PV[y.b] ?? 400, j: !!y.j })) };
  });
  fs.writeFileSync(`${k}/final.json`, JSON.stringify(out, null, 1));
  fs.mkdirSync(`${k}/produljenje/ulaz`, { recursive: true });
  fs.mkdirSync(`${k}/produljenje/izlaz`, { recursive: true });
  const N = 6, n = Math.ceil(out.length / N);
  for (let i = 0; i < N; i++) fs.writeFileSync(`${k}/produljenje/ulaz/${i + 1}.txt`, out.slice(i * n, (i + 1) * n).map((x) =>
    `Q\t${x.code}\t${x.frage}\t${x.grenzen}\nPostojeći: ${x.antworten.map((y) => y.name + (y.aliase.length ? ` (${y.aliase.join("; ")})` : "")).join(", ")}`).join("\n\n") + "\n");
  console.log(`${k}: ${out.length} pitanja, ${out.reduce((s, x) => s + x.antworten.length, 0)} odgovora; ulazi po ${n}`);
}

function sql() {
  const out = JSON.parse(fs.readFileSync(`${k}/final.json`, "utf8"));
  const by = Object.fromEntries(out.map((x) => [x.code, x]));
  let cur = null, dodano = 0;
  const krivo = [];
  for (const f of fs.readdirSync(`${k}/produljenje/izlaz`).sort()) for (const l of fs.readFileSync(`${k}/produljenje/izlaz/${f}`, "utf8").split(/\r?\n/)) {
    if (!l.trim() || l.startsWith("```")) continue;
    const s = l.split("\t");
    if (s[0] === "Q") { cur = by[s[1]?.trim()] ?? null; continue; }
    if (!cur) continue;
    if (s[0] === "KRIVO") { krivo.push(`${cur.code}\t${s[1]}\t${s[2] ?? ""}`); continue; }
    if (s.length < 3 || !/^[1-5]$/.test(s[2].trim())) continue;
    const ime = s[0].trim();
    if (cur.antworten.some((y) => [y.name, ...y.aliase].some((z) => norm(z) === norm(ime)))) continue;
    cur.antworten.push({ nr: String(cur.antworten.length + 1).padStart(3, "0"), name: ime.slice(0, 200),
      aliase: (s[1] ?? "").split(";").map((z) => z.trim()).filter((z) => z && norm(z) !== norm(ime)), pv: PV[+s[2].trim()] ?? 400, j: false, neu: true });
    dodano++;
  }
  ciscenje(out);
  for (const x of out) x.antworten.forEach((y, i) => { y.nr = String(i + 1).padStart(3, "0"); delete y.neu; y.aliase = [...new Map(y.aliase.map((z) => [norm(z), z])).values()]; });
  fs.writeFileSync(`${k}/final.json`, JSON.stringify(out, null, 1));
  fs.writeFileSync(`${k}/krivo.txt`, krivo.join("\n") + "\n");
  const { zg, iso, jez } = ZEMLJA;
  const fr = [], ft = [], an = [], at = [];
  for (const x of out) {
    fr.push({ zielgruppe: zg, edition: "03", code: x.code, gruppe: x.gruppe, untergruppe: x.untergruppe, razina: `nac:${iso}`, typ: "offen", komplett: false,
      kurzliste: false, leichtigkeit: x.leichtigkeit, aktiv: true, freigabe: false, status: "bereit", status_katalog: "Spremno", qa: "00", version: 1,
      antworten_art: "universal", geltung: `land:${iso}`, quelle: `haiku + sonnet + claude ${DANAS} (nacionalno ${iso}, predložak HR, 87-11)`, quelle_sprache: jez, stand: DANAS, meta: {} });
    ft.push({ zielgruppe: zg, edition: "03", code: x.code, sprache: jez, frage: x.frage, grenzen: x.grenzen || null, qa: "00", version: 1 });
    for (const y of x.antworten) {
      an.push({ zielgruppe: zg, edition: "03", code: `${x.code}_${y.nr}`, frage_code: x.code, status: "Aktivno", aktiv: true, jackpot: y.j, qa: "00", version: 1, quelle_sprache: jez });
      at.push({ zielgruppe: zg, edition: "03", code: `${x.code}_${y.nr}`, sprache: jez, name: y.name, aliase: y.aliase, pv_monat: y.pv, pv_quelle: "schaetzung",
        pv_hinweis: `Haiku / Sonnet / Claude poznatost 1–5, ${DANAS}`, qa: "00", version: 1 });
    }
  }
  const lit = (o) => "$j$" + JSON.stringify(o) + "$j$";
  const mig = "../../../supabase/migrations";
  let n = 0;
  for (const [tab, rows] of [["katalog_fragen", fr], ["katalog_fragen_text", ft], ["katalog_antworten", an], ["katalog_antworten_text", at]]) {
    for (let i = 0; i < rows.length; i += 2500) {
      n++;
      const d = rows.slice(i, i + 2500), st = Object.keys(d[0]);
      fs.writeFileSync(`${mig}/20261214190000_nac_${iso.toLowerCase()}_ed03_${String(n).padStart(2, "0")}.sql`,
        `-- 87-11 nacionalna pitanja ${iso}, izdanje 03 (predložak HR): ${tab} (${d.length} redaka), bez odobrenja\n` +
        `insert into public.${tab} (${st.join(", ")})\nselect ${st.join(", ")} from jsonb_populate_recordset(null::public.${tab}, ${lit(d)}::jsonb)\non conflict do nothing;\n`);
    }
  }
  console.log(`${k}: +${dodano} odgovora (Sonnet), ${out.length} pitanja, ${an.length} odgovora; KRIVO ${krivo.length} (krivo.txt); SQL ${n} datoteka`);
}

// Claudeov pregled Sonnet izlaza (izvješća agenata, 14. 12.): u sumnjivim pitanjima van novi odgovori poznatosti 1; poimence krivi; primjeri iz pitanja kao odgovori
function ciscenje(out) {
  const by = Object.fromEntries(out.map((x) => [x.code, x]));
  const nadji = (t) => out.find((x) => x.frage.includes(t));
  const slabi = (...kodovi) => kodovi.forEach((c) => { if (by[c]) by[c].antworten = by[c].antworten.filter((y) => !(y.neu && y.pv <= 400)); });
  const van = (q, test) => { if (q) q.antworten = q.antworten.filter((y) => !(y.neu && test(y.name))); };
  const dodaj = (q, ime, b = 4) => { if (q && !q.antworten.some((y) => norm(y.name) === norm(ime))) q.antworten.push({ name: ime, aliase: [], pv: PV[b], j: false }); };
  let n0 = out.reduce((s, x) => s + x.antworten.length, 0);
  if (k === "sr") {
    slabi("09.01.RS03", "24.01.RS02", "23.03.RS02", "19.06.RS02", "17.04.RS02", "19.05.RS03", "02.03.RS01", "02.05.RS01", "19.04.RS01", "22.04.RS01", "23.06.RS01", "01.05.RS02", "03.06.RS02", "24.03.RS01");
    for (const x of out) van(x, (n) => ["Banja Sladunka", "Čibutkovica", "Most Lazara Hrebeljanovića"].includes(n));
    van(nadji("Euroviziji"), (n) => n === "Ceca");
    van(nadji("bitke"), (n) => /Jasenovac/i.test(n));
    van(nadji("olimpijskom medaljom"), (n) => ["Mihajlo Pupin", "Stefan Jović", "Nikola Milutinov"].includes(n));
    van(nadji("muzej"), (n) => /Slavonij/i.test(n));
    for (const x of out) van(x, (n) => n === "Ivica Osim" || /^Krompir sa /i.test(n) || /^Rakija od /i.test(n) || /^Pita sa /i.test(n) || /^Vrnjci.{6,}/.test(n));
    dodaj(nadji("zimnice"), "Ajvar", 5); dodaj(nadji("vrstu pite"), "Gibanica", 5);
  } else if (k === "us") {
    slabi("01.06.US01", "02.03.US01", "02.04.US01", "02.05.US01", "03.01.US01", "03.02.US01", "03.03.US01", "08.06.US01", "09.01.US01", "09.02.US01", "09.03.US01", "09.04.US01", "11.04.US01", "13.02.US01", "13.03.US01", "13.05.US01", "13.06.US01", "14.01.US01", "14.02.US01", "14.03.US01", "14.04.US01", "14.05.US01", "14.06.US01", "15.03.US01", "16.04.US01", "17.01.US01", "17.03.US01", "17.05.US01", "17.06.US01", "18.01.US01", "18.02.US01");
  } else if (k === "ch") {
    slabi("19.06.CH02", "19.01.CH01", "18.04.CH01");
    for (const x of out) { van(x, (n) => n === "Thomas Mann"); for (const y of x.antworten) { y.name = y.name.replace(/ß/g, "ss"); y.aliase = y.aliase.map((z) => z.replace(/ß/g, "ss")); } }
  } else if (k === "gb") {
    slabi("04.03.GB01", "02.06.GB01", "01.01.GB01", "01.02.GB01", "01.04.GB01", "01.05.GB01", "01.06.GB01", "02.01.GB01", "02.02.GB01", "02.03.GB01", "02.04.GB01", "02.05.GB01", "02.06.GB01", "03.01.GB01", "03.02.GB01", "03.03.GB01", "03.06.GB01", "04.01.GB01", "04.02.GB01", "04.03.GB01", "04.04.GB01", "04.05.GB01", "04.06.GB01", "05.02.GB01", "05.04.GB01", "07.04.GB01");
  } else if (k === "at") {
    slabi("04.05.AT01", "10.04.AT01", "07.03.AT01", "20.06.AT01");
  } else if (k === "de") {
    slabi("01.02.DE01", "04.03.DE01", "04.04.DE01", "04.05.DE01", "19.06.DE02");
    for (const x of out) van(x, (n) => n === "Herr Fuchs");
    van(by["09.06.DE02"], (n) => n === "Trabant");
    slabi("10.04.DE01", "18.03.DE01", "18.04.DE01", "19.05.DE01", "19.06.DE01", "20.01.DE01", "21.01.DE01", "21.03.DE01", "22.02.DE01", "22.04.DE01", "23.01.DE01", "23.02.DE01", "23.03.DE01", "23.04.DE01", "23.05.DE01", "23.06.DE01", "24.01.DE01", "24.02.DE01", "24.03.DE01", "24.04.DE01", "24.05.DE01", "24.06.DE01", "01.05.DE02", "01.03.DE01", "01.06.DE02", "03.06.DE02", "04.06.DE02");
  } else if (k === "bs") {
    for (const x of out) van(x, (n) => ["Hercegovina rosé", "Sudžuk (domaći)", "Borovnica (list)", "Nova godina (drugi dan)"].includes(n));
    dodaj(nadji("polje u Hercegovini"), "Livanjsko polje", 4); dodaj(nadji("bosansku pitu"), "Burek", 5); dodaj(nadji("bosansku pitu"), "Sirnica", 5);
    dodaj(nadji("jelo od povrća"), "Dolma", 4); dodaj(nadji("kahve"), "Džezva", 5);
  }
  if (k === "ca") {
    van(by["22.04.CA01"], (n) => n === "Electric light bulb");
    van(by["05.02.CA01"], (n) => n === "Canada Day");
    by["09.02.CA02"].antworten = by["09.02.CA02"].antworten.filter((y) => y.name !== "Cabot");
  }
  // KRIVO iz izvješća Sonneta (provjereno: očite činjenične greške)
  const bezIme = (q, ime) => { if (q) q.antworten = q.antworten.filter((y) => y.name !== ime); };
  if (k === "fr") bezIme(nadji("jour férié ou une fête religieuse"), "Épiphanie");
  if (k === "it") bezIme(nadji("filastrocca"), "Am stram gram");
  if (k === "sl") bezIme(nadji("registrskih tablicah"), "NG (Nova Gorica)");
  if (k === "xk") { const i = out.findIndex((x) => x.frage.includes("targat")); if (i >= 0) out.splice(i, 1); } // Kosovo: brojčane oznake 01–07, ne slovne
  console.log(`čišćenje: ${n0} → ${out.reduce((s, x) => s + x.antworten.length, 0)} odgovora`);
}

({ final, sql })[korak]();
