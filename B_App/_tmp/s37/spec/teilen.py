DATEI="lib/teilen.ts"
R=[(47,'export function teilenMeldung(r: TeilenErgebnis, kopiertText = "Link kopiert ✓"): string | null {','export function teilenMeldung(r: TeilenErgebnis, kopiertText = t("teilen.link_kopiert")): string | null {'),
 (49,'if (r === "fehler") return "Teilen nicht möglich";','if (r === "fehler") return t("teilen.nicht_moeglich");')]
K={"teilen.link_kopiert":"Link kopiert ✓","teilen.nicht_moeglich":"Teilen nicht möglich"}
