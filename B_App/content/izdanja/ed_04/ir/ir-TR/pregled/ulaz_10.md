# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Simplon" (countries: AT, BE, DE, FR, NL, TR). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Türkçe.

Pregledaj svako pitanje i odluči. Izbaci pitanje ako:
- nije u opsegu igre (KO: vezano uz jednu zemlju ili jezik; IR: samo jedna zemlja regije ili vezano uz jezik; nac: ne pripada toj zemlji ili bi
  Nijemac / Francuz / Amerikanac dao iste odgovore);
- je mali zatvoreni skup (manje od ~15 mogućih odgovora) a nije dobra kratka lista;
- je isto pitanje kao postojeće ili kao drugo u paketu (redak „Sumnjivo“) – dvojbeno se izbacuje, rezerva to pokriva;
- granice nisu jasne ili je pitanje stručno / zbunjujuće.

Za zadržana pitanja:
- **odgovori_van**: netočni odgovori, izmišljeni nazivi, odgovori izvan pitanja ili izvan opsega, duplikati pod drugim imenom.
  Ne izbacuj pojmove samo zato što su iz drugog dijela svijeta (odgovori vrijede za Europu i obje Amerike) – mjerilo je pogled igrača.
- **rakete**: točno 2 odgovora (točni, poznati, ali neočekivani ili duhoviti) – samo ako trenutne (🚀) nisu dobre.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\pregled\izlaz_10.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2403_01 – Söyle: Film uyarlaması yapılmış bir kitabın adı
Granice: Yalnızca kitabın adı (roman, öykü veya günlük), film adı değil. Kitabın bölgede bilinen bir film uyarlaması olmalı.
Odgovori: Yüzüklerin Efendisi; Harry Potter; Sefiller; Monte Kristo Kontu; Rüzgar Gibi Geçti; Baba; Gülün Adı; Parfüm; Sonsuz Öykü; Pippi Uzunçorap; Heidi; Lolita; Bir Bülbülü Öldürmek; Anne Frank'ın Günlüğü; Venedik'te Ölüm; Madam Bovary; Doktor Jivago; Teneke Davul 🚀; Max Havelaar 🚀

### K2403_02 – Söyle: Bir kitap veya yayın türü (ör. atlas, yemek kitabı)
Granice: Türün adı, belirli bir kitap veya yayının adı değil. Edebi türler (roman, şiir, öykü) hariç.
Odgovori: Atlas; Yemek kitabı; Ansiklopedi; Sözlük; Çizgi roman; Dergi; Gazete; Takvim; Ders kitabı; Gezi rehberi; Katalog; Broşür; Fotoğraf albümü; Boyama kitabı 🚀; Telefon rehberi; Resimli kitap; Nota kitabı; Kılavuz kitap; Almanak 🚀

### K2404_02 – Name bir emoji veya emoticon.
Granice: Bilinen bir emoji (🙂, ❤️, 👍) ya da yazı işaretlerinden oluşan bir yüz ifadesi (ör. :)) adı; bayraklar ve tek bir uygulamaya özgü çıkartmalar sayılmaz.
Odgovori: Gülen yüz; Kalp; Başparmak; Ağlayan yüz; Gülen gözyaşları; Gülümseme; Üzgün yüz; Göz kırpan yüz; Şaşkın yüz; Alkış; Ateş; Yıldız; Kusan yüz 🚀; Patlayan kafa 🚀

### K2405_01 – Söyle, Simplon ülkelerinden birçoğunda okullarda ikinci yabancı dil olarak öğrenilen bir dil.
Granice: Dil, en az üç Simplon ülkesinde okullarda yabancı dil olarak öğretilmeli; ana dil olarak konuşulan dil ve göçmen çocuklar için verilen anadil dersleri sayılmaz.
Sumnjivo: preklapanje 0.30
Odgovori: İngilizce; Fransızca; Almanca; İspanyolca; İtalyanca; Rusça 🚀; Hollandaca; Latince 🚀; Yunanca; Portekizce

### K2406_01 – Say bir uğur getirdiğine ya da uğursuzluk getirdiğine inanılan nesne veya batıl inanç.
Granice: Sadece nesneler ve günlük inanışlar; bölgede (AT, BE, DE, FR, NL, TR) yaygın olanlar; tek bir ülkeye özgü olmayanlar; dini ayinler ve tıbbi tedaviler sayılmaz.
Odgovori: Nazar boncuğu; Dört yapraklı yonca; At nalı; Kırılan ayna; On üç sayısı; Kara kedi; Uğur böceği; Parmakları çapraz tutmak 🚀; Tahtaya vurmak; Hamsa 🚀

### K2406_02 – Say bir fablda (masalda ders veren kısa hikâyede) rol alan hayvan karakteri veya türü.
Granice: Sadece hayvanlar; bölgede bilinen fabllardan (Ezop, La Fontaine, Reynaert, Grimm ve benzeri) ve bu bölgede yaygın anlatılan masallardan; tek bir ülkeye özgü olmayan; insanlar, bitkiler ve hayali yaratıklar sayılmaz.
Odgovori: Tilki; Kurt; Aslan; Tavşan; Kaplumbağa; Karınca; Karga; Kuzu; Köpek; Fare; Eşek 🚀; Kurbağa 🚀; Ağustos böceği; Yılan