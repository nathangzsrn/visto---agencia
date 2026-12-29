"""Prueba 40/40: 40 presupuestos INVENTADOS cargados en el tablero real y comparados con un calculo independiente.
Comprueba el programa. No mide horas de entrega ni resultados comerciales."""
import asyncio,csv,random,datetime as D,json
from pathlib import Path
from playwright.async_api import async_playwright
r=random.Random(40); hoy=D.date(2027,1,19); ms=lambda d:int(D.datetime(d.year,d.month,d.day,tzinfo=D.timezone.utc).timestamp()*1000)
TR=['Salón','Dos dormitorios','Vivienda completa','Terraza','Cocina','Galería','Ático','Mirador','Baño','Puerta corredera']; L=[]
est=['si']*6+['no']*8+['es']*13+['ab']*13; r.shuffle(est)
borde=iter([6,7,8,0,1,13,30]); bf=iter([0,-1,1,3,4])
for i,c in enumerate(est,1):
    x=dict(id=f'P-{i:02}',t=r.choice(TR),e=r.randrange(900,14000,50),col=c)
    x['dias']=next(borde,r.randint(2,40)) if c=='ab' else r.randint(5,45)
    if c=='es': x['quien']=r.choice(['Luis','Marta','Nuria']); x['en']=next(bf,r.randint(-3,9))
    if c=='no': x['mot']=r.choice(['Precio','Eligió otra empresa','Aplaza la obra','No responde'])
    L.append(x)
def espera(x,h):   # oraculo independiente
    if x['col']=='ab': n=(h-(hoy-D.timedelta(x['dias']))).days; return 'AVISO' if n>=7 else 'EN PLAZO'
    if x['col']=='es': return 'AVISO' if hoy+D.timedelta(x['en'])<h else 'CON FECHA'
    return {'si':'SI','no':'NO'}[x['col']]
js=json.dumps([{k:v for k,v in dict(id=x['id'],t=x['t'],e=x['e'],col=x['col'],env=ms(hoy-D.timedelta(x['dias'])),quien=x.get('quien'),f=ms(hoy+D.timedelta(x['en'])) if 'en' in x else None,mot=x.get('mot')).items() if v is not None} for x in L])
async def m():
    h=Path('../web/index.html').read_text(encoding='utf8'); assert 'P=base()' in h
    T=Path('../pruebas/p40.html'); T.write_text(h.replace('P=base()','P='+js),encoding='utf8')
    filas=[]; tot=0
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1280,'height':900}); await pg.goto(T.resolve().as_uri())
        dia=hoy
        for paso in range(4):
            V=await pg.evaluate("Object.fromEntries([...document.querySelectorAll('.ficha')].map(f=>[f.dataset.id,[[...document.querySelectorAll('.col')].indexOf(f.closest('.col')),f.classList.contains('vence'),f.querySelector('b').textContent]]))")
            ok=0
            for x in L:
                c,v,e=V[x['id']]; vi={2:'SI',3:'NO'}.get(c) or ('AVISO' if v else ['EN PLAZO','CON FECHA'][c]); es=espera(x,dia); bien=vi==es and int(e.replace('.','').split()[0])==x['e']; ok+=bien
                filas.append([dia,x['id'],x['e'],es,vi,'bien' if bien else 'MAL'])
            eu=await pg.locator('#cab .dato b').first.inner_text(); av=await pg.locator('#cab .dato:nth-child(2) b').inner_text()
            s1=sum(x['e'] for x in L if x['col'] in('ab','es')); a1=sum(espera(x,dia)=='AVISO' for x in L)
            print(dia,f'{ok}/40','euros',int(eu.replace('.','').split()[0])==s1,'avisos',int(av)==a1,a1); tot+=ok
            await pg.click('[data-g=dia]'); dia+=D.timedelta(1)
            while dia.weekday()>4: dia+=D.timedelta(1)
        await b.close()
    T.unlink(); csv.writer(open('../pruebas/resultado_prueba40.csv','w',newline='',encoding='utf8')).writerows([['dia','id','importe','esperado','visto','resultado']]+filas)
    from collections import Counter; print(tot,'de',len(filas),Counter(espera(x,hoy) for x in L))
asyncio.run(m())
