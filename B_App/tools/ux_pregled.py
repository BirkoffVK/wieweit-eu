# Wie weit? – UX pregled u pregledniku s lažnim serverom (Claude, 20. 11. 2026; Sprint 14/15).
# Snima zaslone glavnih prikaza (mobitel 380 px, računalo 1280 px; anonimno i prijavljen) bez pravog Supabasea:
# svi zahtjevi na http://supa.test presreću se (route) i dobivaju odgovore iz ovog skripta.
# Priprema (u kopiji B_App/web, NE na Kresimirovu .env.local):
#   printf 'NEXT_PUBLIC_SUPABASE_URL=http://supa.test\nNEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY=sb_publishable_test\n' > .env.local
#   node scripts/build-data.mjs && npx next build && (cd out && python3 -m http.server 8811 &)
#   pip install playwright && playwright install chromium && python3 ux_pregled.py
# Slike: <m|d>_<anon|an>_<prikaz>.png u trenutnoj mapi. Lažni odgovori (rpc, journeys, profil) po potrebi proširiti.
# Pravilo projekta: build i pregled u pregledniku samo uz izričitu dozvolu Kresimira, u vlastitom okruženju.
import asyncio, json, base64, time, uuid
from playwright.async_api import async_playwright
B="http://localhost:8811"
def jwt(uid, anon):
    h=base64.urlsafe_b64encode(b'{"alg":"HS256","typ":"JWT"}').rstrip(b'=').decode()
    p=base64.urlsafe_b64encode(json.dumps({"sub":uid,"role":"authenticated","is_anonymous":anon,"exp":int(time.time())+3600}).encode()).rstrip(b'=').decode()
    return f"{h}.{p}.sig"
S={"an":False,"uid":str(uuid.uuid4()),"profil":{"fahrgast_nr":"12345678","spitzname":None,"heimat_station":None,"heimat_ort":None,"heimat_region":None}}
def session():
    anon=not S["an"]
    return {"access_token":jwt(S["uid"],anon),"token_type":"bearer","expires_in":3600,"expires_at":int(time.time())+3600,"refresh_token":"r",
            "user":{"id":S["uid"],"aud":"authenticated","role":"authenticated","email":"" if anon else "kresimir@example.de","is_anonymous":anon,"app_metadata":{},"user_metadata":{},"created_at":"2026-11-20T00:00:00Z"}}
E=lambda proz,km,st:{"roh":km,"station":st,"km":km,"km2":proz*500,"moeglich":50000,"proz":proz,"ids":["neubrandenburg","neuruppin"]}
FAHRTEN=[{"origin":"neubrandenburg","destination":"trier","hin_completed_at":f"2026-11-{d}T10:00:00Z","superseded_at":None,"hin_result":E(p,k,"siegen"),"rueck_result":None,"daily_offers":{"game_date":f"2026-11-{d}","country":"de"}} for d,p,k in [(16,40,300),(17,62,450),(19,55,380),(20,78,513)]]
def rpc(name,a):
    if name=="mein_status": return {"angemeldet":S["an"],"abo":None,"probe":None,"probe_moeglich":S["an"],"heimat":None,"heimat_regio":None,"fahrtenbuch":False,"premium":False,"spiele":[]}
    if name=="mein_archiv": return False
    if name=="meine_ligen": return {"angemeldet":S["an"],"grenzen":{"erstellen":2,"mitglied":5,"mitglieder_pro_liga":100,"premium":False},"erstellt":0,"ligen":[]}
    return None
async def route(r):
    u=r.request.url
    if "/auth/v1/signup" in u or "/auth/v1/token" in u: return await r.fulfill(json=session())
    if "/auth/v1/user" in u: return await r.fulfill(json=session()["user"])
    if "/rest/v1/rpc/" in u: return await r.fulfill(json=rpc(u.split("/rpc/")[1].split("?")[0], json.loads(r.request.post_data or "{}")))
    if "/rest/v1/profiles" in u: return await r.fulfill(json=S["profil"])
    if "/rest/v1/journeys" in u: return await r.fulfill(json=FAHRTEN)
    if "/rest/v1/" in u: return await r.fulfill(json=[])
    if "/functions/v1/fahrt" in u: return await r.fulfill(json={"fahrt":None})
    return await r.fulfill(status=404, body="")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for an in (False,True):
            S["an"]=an
            for name,vp in (("m",{"width":380,"height":800}),("d",{"width":1280,"height":900})):
                ctx=await b.new_context(viewport=vp, device_scale_factor=1)
                await ctx.route("http://supa.test/**", route)
                pg=await ctx.new_page()
                t="an" if an else "anon"
                await pg.goto(B+"/"); await pg.wait_for_timeout(1800)
                await pg.screenshot(path=f"{name}_{t}_heute.png")
                await pg.goto(B+"/?ansicht=fahrgast"); await pg.wait_for_timeout(1800)
                await pg.screenshot(path=f"{name}_{t}_fahrgast.png", full_page=True)
                h=await pg.evaluate("document.documentElement.scrollHeight")
                # where is Konto heading
                y=await pg.evaluate("""()=>{const h=[...document.querySelectorAll('h3')].find(x=>x.textContent.trim()==='Konto'); return h? Math.round(h.getBoundingClientRect().top+window.scrollY):null}""")
                print(name,t,"fahrgast visina",h,"Konto na y=",y, "naslovi:", await pg.evaluate("[...document.querySelectorAll('.karte-text h3')].map(x=>x.textContent.trim())"))
                if not an:
                    await pg.goto(B+"/?ansicht=mehr"); await pg.wait_for_timeout(1000); await pg.screenshot(path=f"{name}_mehr.png", full_page=True)
                    await pg.goto(B+"/?ansicht=regeln"); await pg.wait_for_timeout(1000); await pg.screenshot(path=f"{name}_regeln.png", full_page=True)
                    await pg.goto(B+"/?ansicht=karte"); await pg.wait_for_timeout(1000); await pg.screenshot(path=f"{name}_karte.png", full_page=True)
                    await pg.goto(B+"/de/regio/nord/"); await pg.wait_for_timeout(1500); await pg.screenshot(path=f"{name}_sperre.png")
                await ctx.close()
        await b.close()
asyncio.run(main())
