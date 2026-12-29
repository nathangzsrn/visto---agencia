import asyncio
from playwright.async_api import async_playwright
U=''+__import__('pathlib').Path('../web/index.html').resolve().as_uri()+''; ok=0; mal=[]
def t(n,c):
    global ok
    if c: ok+=1
    else: mal.append(n)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':1280,'height':800},color_scheme='light',reduced_motion='reduce'); pg=await c.new_page(); er=[]; red=[]
        pg.on('pageerror',lambda e:er.append(str(e))); pg.on('request',lambda r:red.append(r.url) if r.url.startswith('http') else None)
        await pg.goto(U); T=pg.locator; tx=lambda s:T(s).inner_text()
        t('tema inicial dia',await pg.evaluate('document.documentElement.dataset.tema')=='dia'); await T('#tema').click(); t('cambia a noche',await pg.evaluate('document.documentElement.dataset.tema')=='noche'); t('aria switch',await T('#tema').get_attribute('aria-checked')=='true')
        await pg.reload(); t('recuerda noche',await pg.evaluate('document.documentElement.dataset.tema')=='noche'); await T('#tema').click()
        for r,w in [('si','Sí.'),('no','No.'),('fecha','Luis')]:
            await T(f'#papel [data-r={r}]').click(); t('papel '+r,w in await tx('#papel')); await T('#papel [data-r=otra]').click()
        t('10 bajas',await tx('#bajas')=='10'); await T('.vent.baja').first.click(); t('9 bajas',await tx('#bajas')=='9'); await T('#subir').click(); await pg.wait_for_timeout(1100); t('0 bajas',await tx('#bajas')=='0'); await T('#subir').click(); t('vuelven 10',await tx('#bajas')=='10')
        eu=lambda:tx('#cab .dato:nth-child(1) b'); av=lambda:tx('#cab .dato:nth-child(2) b'); n=lambda i:tx(f'.col:nth-child({i}) h3 span')
        t('suma inicial',await eu()=='49.530 €' and 8400+6200+11750+1980+5300+2450+9600+3850==49530); t('4 avisos',await av()=='4')
        await T('[data-id=V-014] [data-a=fecha]').click(); await T('[data-id=V-014] select').select_option('Nuria'); await T('[data-id=V-014] .paso').click()
        t('V-014 pasa a esperando',await n(1)=='5' and await n(2)=='3'); t('fecha lab.', 'Nuria llama el mié' in await tx('[data-id=V-014]')); t('3 avisos',await av()=='3'); t('euros igual',await eu()=='49.530 €')
        await T('[data-id=V-009] [data-a=si]').click(); t('si resta',await eu()=='41.130 €' and await n(3)=='2')
        await T('[data-id=V-021] [data-a=no]').click(); await T('[data-id=V-021] select').select_option('Aplaza la obra'); await T('[data-id=V-021] .paso').click(); t('no con motivo','Aplaza' in await tx('[data-id=V-021]') and await n(4)=='2' and await eu()=='39.150 €')
        await T('[data-g=inf]').click(); x=await tx('#informe'); t('informe','viernes, 22 de enero de 2027' in x and '39.150 €' in x and 'aplaza la obra (1)' in x and 'V-017' in x); await pg.screenshot(path='../pruebas/informe.png'); await T('[data-c=x]').click()
        for _ in range(3): await T('[data-g=dia]').click()
        t('salta a viernes','viernes, 22' in await tx('#cab')); t('fecha vencida','La fecha ya pasó' in await tx('[data-id=V-014]')); 
        await T('[data-g=dia]').click(); t('salta fin de semana','lunes, 25' in await tx('#cab')); t('V-023 avisa',('10 días' in await tx('[data-id=V-023]')))
        await T('[data-id=V-009] [data-a=reabre]').click(); t('reabre',await n(3)=='1'); await T('[data-id=V-017] [data-a=fecha]').click(); await T('[data-id=V-017] [data-a=cancela]').click(); t('cancelar',await T('#cols form').count()==0)
        await T('[data-g=cero]').click(); t('reinicia',await eu()=='49.530 €')
        async def calc(a,i,mm,d):
            for k,v in zip(['ab','im','ma','di'],[a,i,mm,d]): await T('#c-'+k).fill(str(v))
            return await tx('#res')
        t('calc sirve','600 €' in await calc(20,6000,25,30) and 'conversación' in await tx('#res')); t('calc 14',"pocos" in await calc(14,6000,25,30)); t('calc 15 bajo','no sale' in await calc(15,2000,25,30)); t('calc 65','momento' in await calc(40,9000,30,65)); t('calc 60','conversación' in await calc(40,9000,30,60))
        t('sin red',not red); t('sin errores',not er)
        t('nombres accesibles',await pg.evaluate("[...document.querySelectorAll('button,a,input')].every(e=>(e.getAttribute('aria-label')||e.textContent.trim()||e.labels?.length))"))
        t('un h1',await T('h1').count()==1)
        for w,h in [(1280,720),(1920,1080),(1024,768),(768,1024),(360,640),(320,640)]:
            await pg.set_viewport_size({'width':w,'height':h}); await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(150)
            o=await pg.evaluate("[document.documentElement.scrollWidth-innerWidth,document.querySelector('.objetos .papel').getBoundingClientRect().top-document.querySelector('.acciones').getBoundingClientRect().bottom]"); t(f'{w} sin desborde',o[0]<=0); t(f'{w} papel separado ({o[1]:.0f})',o[1]>=8); await pg.screenshot(path=f'../pruebas/t{w}.png')
        await b.close()
    print(ok,'correctas; fallos:',mal)
asyncio.run(m())
