// Sprint 107-13 / 107-16: skok na odjeljak (#id). Stranice se slažu tek kad stignu podaci, pa se na odjeljak čeka i, dok se iznad njega još
// nešto učitava, ponovno poravna; čim korisnik sam lista ili klikne, prestaje.
let stani: (() => void) | null = null;

export function springeZu(id: string, naziv = false) {
  stani?.();
  if (!id) return;
  const kraj = Date.now() + 8000;
  let nadjeno = 0;
  let zadnje = -1;
  const i = window.setInterval(() => {
    const el = document.getElementById(id);
    if (el) {
      nadjeno ||= Date.now();
      const y = Math.round(el.getBoundingClientRect().top + window.scrollY);
      if (y !== zadnje) el.scrollIntoView({ block: "start" });
      zadnje = y;
    }
    if (Date.now() > kraj || (nadjeno && Date.now() - nadjeno > 2500)) stani?.();
  }, 120);
  const prekid = () => stani?.();
  const DOG = ["wheel", "touchmove", "keydown", "pointerdown"] as const;
  // klik ili Enter koji je pokrenuo skok ne smije ga odmah prekinuti
  const z = window.setTimeout(() => DOG.forEach((d) => window.addEventListener(d, prekid, { passive: true })), 50);
  stani = () => {
    window.clearInterval(i);
    window.clearTimeout(z);
    DOG.forEach((d) => window.removeEventListener(d, prekid));
    stani = null;
  };
  if (naziv) window.history.replaceState(window.history.state, "", `#${id}`);
}
