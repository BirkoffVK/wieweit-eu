# Sprint 40b (27. 11. 2026): navigacija javnih stranica Workera (Reisen, Bahnhof, Erfolge) = ista kao u igri –
# vlastite dvobojne SVG ikone (web/components/Icons.tsx, Sprint 31) umjesto 5 emojija, isti razmaci i veličine.
# Pokretanje iz B_App: python _tmp/duell_qa/patch_worker_navi.py   (prije toga kopija src u _tmp/vor_40b_navi/)
import os, re, shutil, sys

B = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # B_App
SRC = os.path.join(B, "worker", "src")
BK = os.path.join(B, "_tmp", "vor_40b_navi")
os.makedirs(BK, exist_ok=True)
for f in ("seiten.ts", "stil.ts"):
    shutil.copy(os.path.join(SRC, f), os.path.join(BK, f))

A = "var(--gelb)"
SVG = {
    "heute": f'<svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M3 6.5A2.5 2.5 0 0 1 5.5 4h13A2.5 2.5 0 0 1 21 6.5V9a2.5 2.5 0 0 0 0 5v2.5a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 16.5V14a2.5 2.5 0 0 0 0-5V6.5Z"/><path fill="{A}" d="M12 7.6l1.25 2.55 2.8.4-2.03 1.98.48 2.79L12 14l-2.5 1.32.48-2.79-2.03-1.98 2.8-.4L12 7.6Z"/></svg>',
    "freunde": f'<svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><circle cx="15.5" cy="8" r="3.2" fill="{A}"/><path fill="{A}" d="M10.6 19c.3-3.2 2.4-5.5 4.9-5.5s4.6 2.3 4.9 5.5H10.6Z"/><circle cx="8.5" cy="8.5" r="3.6" fill="currentColor"/><path fill="currentColor" d="M2.5 20c.3-3.7 2.9-6.3 6-6.3s5.7 2.6 6 6.3h-12Z"/></svg>',
    "duell": f'<svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M4 3h3.2l8.6 8.6-1.6 1.6L5.6 4.6 4 3Zm16 0h-3.2l-8.6 8.6 1.6 1.6 8.6-8.6L20 3Z"/><path fill="{A}" d="M6.2 13.4l1.4-1.4 4.4 4.4-1.4 1.4-1-1-2.4 2.4.7.7-1.4 1.4-3.5-3.5 1.4-1.4.7.7 2.4-2.4-1.3-1.3Zm11.6 0-1.4-1.4-4.4 4.4 1.4 1.4 1-1 2.4 2.4-.7.7 1.4 1.4 3.5-3.5-1.4-1.4-.7.7-2.4-2.4 1.3-1.3Z"/></svg>',
    "reisen": f'<svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M6 4.5A2.5 2.5 0 0 1 8.5 2h7A2.5 2.5 0 0 1 18 4.5V15a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3V4.5Zm2 1.5v4h8V6H8Z"/><circle cx="9" cy="14.2" r="1.3" fill="{A}"/><circle cx="15" cy="14.2" r="1.3" fill="{A}"/><path fill="currentColor" d="M8.2 18.5h2.2L8.6 22H6.4l1.8-3.5Zm5.4 0h2.2l1.8 3.5h-2.2l-1.8-3.5Z"/></svg>',
    "mehr": f'<svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M10.3 2h3.4l.5 2.6c.6.2 1.2.5 1.7.9l2.5-.9 1.7 2.9-2 1.7c.1.6.1 1.2 0 1.8l2 1.7-1.7 2.9-2.5-.9c-.5.4-1.1.7-1.7.9l-.5 2.6h-3.4l-.5-2.6c-.6-.2-1.2-.5-1.7-.9l-2.5.9-1.7-2.9 2-1.7a6 6 0 0 1 0-1.8l-2-1.7L5.6 3.6l2.5.9c.5-.4 1.1-.7 1.7-.9L10.3 2Z" transform="translate(0 2)"/><circle cx="12" cy="12" r="3" fill="{A}"/></svg>',
    "konto": f'<svg class="navi-icon konto-icon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="8" r="4" fill="currentColor"/><path fill="currentColor" d="M4 20.5c.4-4.2 3.7-7 8-7s7.6 2.8 8 7H4Z"/><circle cx="18" cy="5" r="2.6" fill="{A}"/></svg>',
}

p = os.path.join(SRC, "seiten.ts")
s = open(p, encoding="utf-8").read()
for emoji, key in (("🎫", "heute"), ("👥", "freunde"), ("⚔️", "duell"), ("🚆", "reisen"), ("⚙️", "mehr")):
    old = f'<span class="e" aria-hidden="true">{emoji}</span>'
    assert old in s, emoji
    s = s.replace(old, SVG[key], 1)
old = '<a class="rund" id="konto-link" href="/?ansicht=fahrgast" title="${esc(T("pfad.fahrgast"))}" aria-label="${esc(T("pfad.fahrgast"))}">👤</a>'
assert old in s
s = s.replace(old, '<a class="rund" id="konto-link" href="/?ansicht=fahrgast" title="${esc(T("pfad.fahrgast"))}" aria-label="${esc(T("pfad.fahrgast"))}">' + SVG["konto"] + "</a>")
open(p, "w", encoding="utf-8", newline="\n").write(s)

p = os.path.join(SRC, "stil.ts")
s = open(p, encoding="utf-8").read()
old = ".navi .e { font-size: 1.3rem; line-height: 1.1; }"
assert old in s
s = s.replace(old, """.navi .e { font-size: 1.3rem; line-height: 1.1; }
.navi-icon { width: 24px; height: 24px; display: block; color: var(--leise); }
.navi a.an .navi-icon { color: var(--radnja); }
.rund .konto-icon { width: 20px; height: 20px; color: var(--tinte); }""")
# računalo: ikona + natpis u redu, kao u igri (globals.css: flex-direction row, gap 8px, font-size 1rem, padding 8px 14px)
old2 = "  .navi { position: static; flex: 1; justify-content: center; gap: 4px; background: none; border: 0; padding: 0; }"
assert old2 in s
s = s.replace(old2, old2 + "\n  .navi a { flex: 0 0 auto; flex-direction: row; gap: 8px; font-size: 1rem; padding: 8px 14px; }")
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok – worker/src/seiten.ts + stil.ts; kopija u _tmp/vor_40b_navi/")
