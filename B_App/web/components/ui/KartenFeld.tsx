// 56-01 / 56-02 (odluka Kresimira 2. 12. 2026): okvir karte koji stoji GORE na stranici (landscape, u toku stranice – listanjem odlazi gore).
// Isti izgled u glavnoj igri, Regio, Duellu i Lernenu; CSS .karte-rahmen / .mini-karte (globals.css, blok 56-02).
export function KartenFeld({ mini, klasse, children }: { mini?: boolean; klasse?: string; children: React.ReactNode }) {
  return <div className={["karte-rahmen", mini ? "mini-karte" : "", klasse ?? ""].join(" ").trim()}>{children}</div>;
}
