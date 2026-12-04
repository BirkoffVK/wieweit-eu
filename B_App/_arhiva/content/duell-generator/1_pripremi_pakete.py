import os
import re
import json
import glob
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "source-liste", "DE-DE"))
GOTOVI_DIR = os.path.join(BASE_DIR, "gotovi_excel")
PAKETI_DIR = os.path.join(BASE_DIR, "ulazni_paketi")
ODGOVORI_DIR = os.path.join(BASE_DIR, "odgovori_hydrogen")
CILJNA_VELICINA = 95  # okvirno 80–115 pitanja po paketu

INAKTIVNI_STATUSI = {"neaktivno", "odbijeno", "inaktiv", "entfernt"}

os.makedirs(GOTOVI_DIR, exist_ok=True)
os.makedirs(PAKETI_DIR, exist_ok=True)
os.makedirs(ODGOVORI_DIR, exist_ok=True)


def odredi_ligu_i_grupu(filename: str):
    base = os.path.basename(filename)
    prefix_map = {
        "R1": "de-regio-nord",
        "R2": "de-regio-ost",
        "R3": "de-regio-west",
        "R4": "de-regio-suedwest",
        "R5": "de-regio-bayern",
    }
    liga = "de"
    for p, l_val in prefix_map.items():
        if base.upper().startswith(p + " ") or base.upper().startswith(p + "_"):
            liga = l_val
            break
    m = re.match(r"^(?:R\d[\s_]+)?(\d{2})\b", base, re.IGNORECASE)
    grupa = m.group(1) if m else None
    paket = f"{liga}-{grupa}" if grupa else None
    return liga, grupa, paket


def pronadji_izvorne_datoteke(source_dir: str):
    odabrane = {}  # (liga, grupa) -> putanja
    for path in sorted(glob.glob(os.path.join(source_dir, "*.xlsx"))):
        base = os.path.basename(path)
        if base.startswith("~$"):
            continue
        liga, grupa, _ = odredi_ligu_i_grupu(base)
        if not grupa or grupa == "00":  # preskače 00 Katalog pitanja
            continue
        kljuc = (liga, grupa)
        je_prosirena = "prosirena" in base.lower()
        if kljuc not in odabrane or je_prosirena:
            odabrane[kljuc] = path
    return [odabrane[k] for k in sorted(odabrane.keys())]


def ucitaj_vec_obradjeno(gotovi_dir: str):
    obradjeni_kodovi = set()
    max_nr_po_podgrupi = {}      # (liga, grupa, pg_kratko) -> max nr
    max_dio_po_podgrupi = {}     # (liga, grupa, pg_kratko) -> max dio

    for path in glob.glob(os.path.join(gotovi_dir, "**", "duell_*.xlsx"), recursive=True):
        fname = os.path.basename(path)
        m = re.match(r"duell_(.+?)_(\d{2})_(\d{2})_(\d{2})\.xlsx$", fname)
        if m:
            f_liga, f_grp, f_pg, f_dio = m.group(1), m.group(2), m.group(3), int(m.group(4))
            k = (f_liga, f_grp, f_pg)
            max_dio_po_podgrupi[k] = max(max_dio_po_podgrupi.get(k, 0), f_dio)
        try:
            df_done = pd.read_excel(path, sheet_name="Fragen")
            if "begriff_code" in df_done.columns:
                obradjeni_kodovi.update(df_done["begriff_code"].dropna().astype(str).str.strip())
            if {"liga", "gruppe", "nr"}.issubset(df_done.columns):
                for (l_val, grp_val), sub in df_done.groupby(["liga", "gruppe"]):
                    grp_str = str(grp_val).strip()
                    if "." in grp_str:
                        g_part, pg_part = grp_str.split(".", 1)
                        k = (str(l_val).strip(), g_part.zfill(2), pg_part.zfill(2))
                        max_nr_po_podgrupi[k] = max(
                            max_nr_po_podgrupi.get(k, 0), int(sub["nr"].max())
                        )
        except Exception as e:
            print(f"Upozorenje pri čitanju {fname}: {e}")

    return obradjeni_kodovi, max_nr_po_podgrupi, max_dio_po_podgrupi


def pronadji_header_red(excel_path: str, sheet_name: str) -> int:
    preview = pd.read_excel(excel_path, sheet_name=sheet_name, header=None, nrows=15)
    for idx, row in preview.iterrows():
        vals = [str(v).strip() for v in row.values if pd.notna(v)]
        if "Šifra odgovora" in vals and "Kanonski odgovor (DE)" in vals:
            return int(idx)
    return 8


def obradi_izvorni_excel(excel_path: str, obradjeni_kodovi, max_nr_po_pg, max_dio_po_pg):
    base = os.path.basename(excel_path)
    liga, grupa, paket = odredi_ligu_i_grupu(base)
    if "prosirena" not in base.lower():
        print(f"[NAPOMENA] Grupa {grupa} nema '- prosirena verzija.xlsx' na disku, koristim: {base}")

    grp_paketi_dir = os.path.join(PAKETI_DIR, grupa)
    os.makedirs(grp_paketi_dir, exist_ok=True)
    os.makedirs(os.path.join(ODGOVORI_DIR, grupa), exist_ok=True)

    xls = pd.ExcelFile(excel_path)
    kreirano = 0

    for sheet in xls.sheet_names:
        if not re.match(r"^\d{2}\.\d{2}$", str(sheet).strip()):
            continue

        podgrupa_puna = str(sheet).strip()
        pg_kratko = podgrupa_puna.split(".")[1].zfill(2)
        kljuc_pg = (liga, grupa, pg_kratko)

        h_row = pronadji_header_red(excel_path, sheet)
        df = pd.read_excel(xls, sheet_name=sheet, header=h_row)
        df = df[df["Šifra odgovora"].notna() & df["Kanonski odgovor (DE)"].notna()].copy()

        df["status_clean"] = df["Status"].fillna("").astype(str).str.strip().str.lower()
        iskljuceni_mask = df["status_clean"].isin(INAKTIVNI_STATUSI)
        df_aktivni = df[~iskljuceni_mask].copy()

        pools = {}
        for k_code, grp in df_aktivni.groupby("Šifra pitanja", sort=False):
            k_str = str(k_code).strip()
            pools[k_str] = {
                "katalog_frage": str(grp["Pitanje (DE)"].iloc[0]).strip(),
                "terms": [str(x).strip() for x in grp["Kanonski odgovor (DE)"].tolist()],
            }

        df_preostali = df_aktivni[
            ~df_aktivni["Šifra odgovora"].astype(str).str.strip().isin(obradjeni_kodovi)
        ].copy()

        if df_preostali.empty:
            continue

        blokovi = []
        trenutni_redci = []
        trenutni_iskljuceni = 0

        for k_code, grp in df_preostali.groupby("Šifra pitanja", sort=False):
            k_str = str(k_code).strip()
            redci_liste = grp.to_dict("records")
            isklj_u_listi = int(
                df[iskljuceni_mask & (df["Šifra pitanja"].astype(str).str.strip() == k_str)].shape[0]
            )

            if trenutni_redci and (len(trenutni_redci) + len(redci_liste) > CILJNA_VELICINA + 20):
                blokovi.append((trenutni_redci, trenutni_iskljuceni))
                trenutni_redci = []
                trenutni_iskljuceni = 0

            trenutni_redci.extend(redci_liste)
            trenutni_iskljuceni += isklj_u_listi

        if trenutni_redci:
            blokovi.append((trenutni_redci, trenutni_iskljuceni))

        start_nr = max_nr_po_pg.get(kljuc_pg, 0) + 1
        dio_idx = max_dio_po_pg.get(kljuc_pg, 0)

        for blok_redci, isklj_broj in blokovi:
            dio_idx += 1
            izlazni_naziv = f"duell_{liga}_{grupa}_{pg_kratko}_{dio_idx:02d}.xlsx"
            paket_naziv = f"paket_duell_{liga}_{grupa}_{pg_kratko}_{dio_idx:02d}.json"

            koristeni_k_kodovi = list(dict.fromkeys(str(r["Šifra pitanja"]).strip() for r in blok_redci))
            aktivni_pools = {k: pools[k] for k in koristeni_k_kodovi}

            items = [
                [
                    str(r["Šifra odgovora"]).strip(),
                    str(r["Šifra pitanja"]).strip(),
                    str(r["Kanonski odgovor (DE)"]).strip(),
                ]
                for r in blok_redci
            ]

            payload = {
                "meta": {
                    "source_file": base,
                    "target_excel": izlazni_naziv,
                    "liga": liga,
                    "paket": paket,
                    "grupa_dir": grupa,
                    "gruppe": podgrupa_puna,
                    "start_nr": start_nr,
                    "excluded_rows": isklj_broj,
                },
                "pools": aktivni_pools,
                "items": items,
            }

            out_path = os.path.join(grp_paketi_dir, paket_naziv)
            with open(out_path, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))

            start_nr += len(items)
            kreirano += 1

    print(f"Grupa {grupa} ({base}): pripremljeno {kreirano} paketa u '{grp_paketi_dir}/'")
    return kreirano


def main():
    datoteke = pronadji_izvorne_datoteke(SOURCE_DIR)
    if not datoteke:
        print(f"Nema pronađenih Excel datoteka u {os.path.abspath(SOURCE_DIR)}")
        return

    obradjeni_kodovi, max_nr_po_pg, max_dio_po_pg = ucitaj_vec_obradjeno(GOTOVI_DIR)
    print(f"Već obrađeno pojmova u '{GOTOVI_DIR}/': {len(obradjeni_kodovi)}\n")

    ukupno = 0
    for path in datoteke:
        ukupno += obradi_izvorni_excel(path, obradjeni_kodovi, max_nr_po_pg, max_dio_po_pg)

    print(f"\nGotovo! Ukupno pripremljeno novih paketa: {ukupno}.")


if __name__ == "__main__":
    main()