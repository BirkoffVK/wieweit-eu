# Finalni modeli

## Zadnja zauzeta šifra

```bash
cd A_Doku/AB_Art/blender/oglas && grep -oE "^\| F[PK][0-9]+" KATALOG_FINALNIH.md | sort -u | tail -1
```

## Postupak

1. **Najprije katalog.** Skripta čita putanju iz kataloga, pa bez retka gradnja pada.
   - Tablica „2. Modeli“: šifra, naziv, `predmeti`, datoteka `predmeti/FP0nn_Naziv.blend`, dijelovi, izvor, filmovi, stanje.
   - Tablica „3. Veze“: uzorak objekta u epizodi, finalni dio, Kit (`-` = epizoda), Aktivno, napomena.
     - Instanca iz kita u čistoj sceni zove se `I_<X>_<KitObjekt>`, npr. `I_UR_Stolica*_UR_Stolica`; lokalni predmet `EPNN_*`.
     - Za zamjenu u samom kitu dodaj drugi redak s nazivom kita, Aktivno `ne`, napomena „nakon pregleda“.
   - Tablica „4. Filmovi“: redak za epizodu ako ga nema. Pomakni „Sljedeće slobodne“ u poglavlju 1.
2. **Mjere:** ako model zamjenjuje kitov, pročitaj njegovu funkciju u modulu kita (`ured.py`, `kuhinja.py`, `kafic_unutra.py`, `ulica.py`,
   `park.py`, `dnevni.py`, `kolodvor.py`, `aerodrom.py`) i zadrži ishodište, smjer (lice prema −y) i mjere dodira (visina sjedala, vrh stola,
   ručka). Animacije ovise o njima.
3. **Skripta** `finalni/predmeti/FP0nn_Naziv.py` po predlošku ispod.
4. **Gradnja** (više modela usporedno): `blender -b --factory-startup --python finalni.py -- gradi FP0nn`.
5. `finalni.py -- provjeri` mora javiti U REDU.
6. Model upiši u `wie-weit-filmovi-popis-asseta-i-animacija.md` (rečenica o finalnim predmetima).

## Predložak

```python
# FP0nn Naziv (izvor, EPnn). JEDINA skripta koja gradi FP0nn_Naziv.blend.
# v1 (datum): mjere, ishodište, smjer, što je na modelu; koje dijelove film pomiče.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))

MH = L.drvo(L.postavi(L.mat("FP0nn_Hrast", "#C2935E", 0.4), Coat_Weight=0.25), os="X", tamnije=0.8, gustoca=45.0)
MM = L.mat("FP0nn_Mjed", "#C9A05A", 0.28, metal=0.95)
g = Gradnja("FP0nn_Naziv", [MH])
L.zaobljeno(g, V(0, 0, 0.74), (1.6, 0.75, 0.04), MH, 0.01, seg=4)
g.rod(V(-0.1, -0.36, 0.5), V(0.1, -0.36, 0.5), 0.006, MM, seg=12)
o = g.obj(None, None, bevel=0.003, segs=2)
L.zapisi("FP0nn", [o], opis="v1: kratki opis")
```

`Gradnja`: `box(c,size,m,rot)`, `cyl(c,r,depth,m,axis,seg,r2,rot)`, `ploca(c,w,h,r,t,m,rot,seg)` (zaobljena ploča u x,z, debljina y),
`sphere(c,r,m,seg,scale,rot)`, `lathe(c,[(r,h)…],m,axis,seg)` (sve okruglo: šalice, zvona, sjenila), `torus(c,R,r,m)`, `rod(p,q,r,m,seg)`.
`finalni_lib`: `mat`, `mat_rgb` (emisija), `postavi`, `tkanina`, `drvo`, `staklo`, `zaobljeno`, `rezac` + `oduzmi` (rupe).
Uzori: drvo i metal `FP040_UredskiStol.py`, tapecirano `FP041_UredskaStolica.py`, svjetleći dijelovi `FP042_Racunalo.py` i `FP044_LampaSenzor.py`,
staklo i pokretna vrata `FP026_Hladnjak.py`, hrana `FP027_Torta.py`.

## Što model čini finalnim

- Zaobljeni rubovi svuda. Oštar kvadar izgleda kao proba.
- Dva do četiri materijala s različitim sjajem (drvo, emajl, mjed, tkanina), sve u našoj paleti: petrolej `#2F747D`, krem, topli hrast,
  mjed, jedan topli naglasak. Bez marki i logotipa.
- Jedan do tri detalja koji se vide na mobitelu (šav, fuga, ručka, pruga). Sitnije od 5 mm ne vrijedi raditi.
- Siluetu mora prepoznati netko tko film gleda na mobitelu. Mali predmet koji nosi priču smije biti 1,3-1,5 puta veći od stvarnog.
- Dorađena je i strana koju gleda kamera: u EP30 su to bila leđa stola i monitora.
- **Dio koji se u filmu pomiče je zaseban objekt** (vrata, tipka, zvono, krilo) s ishodištem u osi pokreta.
- **Ono što film pali i gasi:** jačina svjetla iz alfe boje objekta (Object Info → Alpha), vidi FP044. Tako model ostaje povezan.
- Nikad dvije plohe u istoj ravnini, ni skrivene: slojevi razmaknuti barem 2-6 mm.

## Upotreba u skripti epizode

Lokalni predmet od dijelova finalnog modela (funkcija `fin` iz `ep30_senzor_krug2.py`):

```python
import finalni
MJ = KT.MJ
def fin(dio, ime, loc, rz=0.0):
    m, nema = finalni._ucitaj(finalni.put_modela(dio.split("_")[0]), (dio,)); assert not nema, nema
    o = bpy.data.objects.new(ime, m[dio]); scn.collection.objects.link(o)
    o.scale = (MJ,) * 3; o.location = Vector(loc); o.rotation_euler.z = rz; return o
```

Lokalne koordinate djece i točaka na takvom objektu dijele se s `MJ`. Povezivanje mijenja samo mrežu i materijale; položaj i animacija ostaju epizodi.
