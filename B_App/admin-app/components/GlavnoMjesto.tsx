"use client";
// Sprint 107-15 (Kresimir 27. 12. 2026, odluka P6): svaka stvar ima jedno glavno mjesto gdje se uređuje; drugdje je sažetak i ova poveznica.
import Link from "next/link";
import { t, type TextKey } from "@web/lib/texte";

export function GlavnoMjesto({ href, put, onClick }: { href: string; put: TextKey[]; onClick?: () => void }) {
  return (
    <Link className="a-knopf klein" href={href} onClick={onClick}>
      {t("admin.mj_link", { put: put.map((k) => t(k)).join(" › ") })}
    </Link>
  );
}
