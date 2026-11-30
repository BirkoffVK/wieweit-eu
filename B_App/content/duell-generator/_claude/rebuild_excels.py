import sys,os,glob,json,time
sys.path.insert(0,os.getcwd())
import importlib.util
spec=importlib.util.spec_from_file_location('s2','2_sastavi_i_provjeri_excel.py'); s2=importlib.util.module_from_spec(spec); spec.loader.exec_module(s2)
import openpyxl
PRE='Claude-Entwurf (nicht web-geprüft)'
def patch(f):
    wb=openpyxl.load_workbook(f); ws=wb['Fragen']
    h={c.value:i+1 for i,c in enumerate(ws[1])}
    for r in range(2,ws.max_row+1):
        c=ws.cell(r,h['hinweis']); old=c.value or ''
        if str(old).startswith(PRE): continue
        c.value=PRE+('; '+old if old and old!='geprüft: wissen' else '')
    wb.save(f)
t0=time.time(); n=0; rest=0; err=0
for o in sorted(glob.glob('odgovori_hydrogen/[0-9]*/odgovor_*.json')):
    key=os.path.basename(o)[:-5].replace('odgovor_','',1)
    g=key.split('_')[2]; f=f'gotovi_excel/{g}/{key}.xlsx'
    if os.path.exists(f) and os.path.getmtime(f)>os.path.getmtime(o):
        if time.time()-t0>140: rest+=1; continue
        try:
            wb=openpyxl.load_workbook(f,read_only=True); ws=wb['Fragen']; hh=[c.value for c in next(ws.iter_rows(max_row=1))]; v=next(ws.iter_rows(min_row=2,max_row=2))[hh.index('hinweis')].value; wb.close()
            if not str(v or '').startswith(PRE): patch(f); n+=1
        except Exception as e: print('PGRESKA',key,repr(e)[:80])
        continue
    if time.time()-t0>140: rest+=1; continue
    p=f'ulazni_paketi/{g}/paket_{key}.json'
    if not os.path.exists(p): p=f'ulazni_paketi/{g}/done/paket_{key}.json'
    if not os.path.exists(p): print('NEMA',key); continue
    try:
        if not json.load(open(o,encoding='utf-8')): continue
        import io,contextlib
        with contextlib.redirect_stdout(io.StringIO()): s2.obradi_par(p,o); patch(f); n+=1
    except Exception as e: print('GRESKA',key,repr(e)[:100]); err+=1; open(f+'.err','w').close() if False else None
print('NAPRAVLJENO',n,'PREOSTALO',rest,'ERR',err)
