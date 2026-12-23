// 23. 12. 2026 (Kresimir: „za svako postignuće jedna lijepa ikona koja se sigurno uvijek učita“, „ne previše teksta, bez imena“):
// slika za pregled poveznice postignuća (WhatsApp, Facebook …) – 1200 × 630 JPEG: značka (obrub razine + ikona) kao povod, logo, WieWeit? i wieweit.com.
// Crta se u pregledniku admina i sprema u Storage (bucket erfolge, og/<ikona>-<razina>.jpg); Worker je daje kao og:image
// (/erfolge/og/<ikona>-<razina>.jpg, bez nje zajednička /og.png). Izgled kao web/public/og.png.
import { sb } from "./admin";

const W = 1200, H = 630, TRAKA = 22;
export const RAZINE = 8;

const slika = (src: string) =>
  new Promise<HTMLImageElement>((ok, ne) => {
    const i = new Image();
    i.crossOrigin = "anonymous"; // ikona iz Storagea – bez toga canvas se ne smije spremiti
    i.onload = () => ok(i);
    i.onerror = () => ne(new Error(src));
    i.src = src;
  });

let fontovi: Promise<void> | null = null;
function fontoviUcitaj() {
  fontovi ??= (async () => {
    const f = ["700", "600"].map((w) => new FontFace("PoppinsK", `url(/fonts/poppins-latin-${w}-normal.woff2)`, { weight: w }));
    await Promise.all(f.map((x) => x.load()));
    f.forEach((x) => document.fonts.add(x));
  })();
  return fontovi;
}

/** Kartica jedne razine: ikona (adresa slike) na obrubu razine 1–8. */
async function kartica(ikona: HTMLImageElement, logo: HTMLImageElement, razina: number): Promise<Blob> {
  const rand = await slika(`/erfolge-rand/${razina}.webp`);
  const cv = document.createElement("canvas");
  cv.width = W;
  cv.height = H;
  const c = cv.getContext("2d")!;
  const g = c.createRadialGradient(W * 0.78, H * 0.2, 0, W * 0.78, H * 0.2, W);
  g.addColorStop(0, "#FFFFFF");
  g.addColorStop(0.55, "#F5F6F3");
  g.addColorStop(1, "#ECEFEA");
  c.fillStyle = g;
  c.fillRect(0, 0, W, H);
  // blijeda mreža pruga (kao og.png)
  c.strokeStyle = "rgba(28,110,140,.10)";
  c.lineWidth = 3;
  c.fillStyle = "rgba(28,110,140,.14)";
  const linije = [
    [[-20, 520], [120, 470], [240, 540], [380, 500]],
    [[820, 80], [940, 40], [1060, 110], [1220, 70]],
    [[1060, 110], [1100, 230], [1220, 260]],
    [[880, 600], [1000, 540], [1140, 590]],
    [[1000, 540], [1060, 450], [1220, 430]],
  ];
  for (const l of linije) {
    c.beginPath();
    l.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y)));
    c.stroke();
  }
  for (const [x, y] of [[120, 470], [240, 540], [940, 40], [1060, 110], [1100, 230], [1000, 540], [1060, 450]]) {
    c.beginPath();
    c.arc(x, y, 9, 0, 2 * Math.PI);
    c.fill();
  }
  // značka je samo povod (Kresimir 23. 12.: „reklamiramo wieweit.com“) – manja, lijevo: sjena, obrub razine, ikona
  const M = 50, visina = H - TRAKA, B = 300, by = (visina - B) / 2;
  c.imageSmoothingQuality = "high";
  c.save();
  c.shadowColor = "rgba(20,25,28,.22)";
  c.shadowBlur = 40;
  c.shadowOffsetY = 14;
  c.drawImage(rand, M, by, B, B);
  c.restore();
  c.drawImage(ikona, M, by, B, B);
  // desno kao zaglavlje igre: logo + WieWeit? (Poppins 700), ispod wieweit.com (Poppins 600) – ispunjava širinu
  const x0 = M + B + 50, sirina = W - M - x0;
  c.font = "700 100px PoppinsK";
  const LH = 1.3, LW = LH * 0.8, RAZ = 0.14; // logo: visina i širina po pikselu fonta, razmak do natpisa
  const px = Math.floor(sirina / (c.measureText("WieWeit?").width / 100 + LW + RAZ));
  const lh = px * LH, lw = lh * 0.8, url = Math.round(px * 0.5);
  const ly = (visina - (lh + px * 0.12 + url)) / 2, tx = x0 + lw + px * RAZ, ny = ly + lh * 0.8;
  c.drawImage(logo, x0, ly, lw, lh);
  c.font = `700 ${px}px PoppinsK`;
  c.fillStyle = "#14191C";
  c.fillText("WieWeit", tx, ny);
  c.fillStyle = "#F4B41E";
  c.fillText("?", tx + c.measureText("WieWeit").width, ny);
  c.font = `600 ${url}px PoppinsK`;
  c.fillStyle = "#1C6E8C";
  c.fillText("wieweit.com", tx + px * 0.03, ly + lh + px * 0.12 + url * 0.75);
  c.fillRect(0, H - TRAKA, W, TRAKA);
  c.fillStyle = "#F4B41E";
  c.fillRect(W - 180, H - TRAKA, 180, TRAKA);
  return new Promise((ok, ne) => cv.toBlob((b) => (b ? ok(b) : ne(new Error("canvas"))), "image/jpeg", 0.88));
}

/** Kartice svih razina za jednu ikonu → Storage. false = ikone nema (ništa se ne sprema). */
export async function karticeSpremi(ime: string): Promise<boolean> {
  await fontoviUcitaj();
  const store = sb().storage.from("erfolge");
  let ikona: HTMLImageElement;
  try {
    ikona = await slika(`${store.getPublicUrl(`${ime}.webp`).data.publicUrl}?k=${Date.now()}`);
  } catch {
    return false;
  }
  const logo = await slika("/wieweit-logo.svg");
  for (let r = 1; r <= RAZINE; r++) {
    const blob = await kartica(ikona, logo, r);
    const { error } = await store.upload(`og/${ime}-${r}.jpg`, blob, { upsert: true, contentType: "image/jpeg", cacheControl: "3600" });
    if (error) throw new Error(error.message);
  }
  return true;
}
