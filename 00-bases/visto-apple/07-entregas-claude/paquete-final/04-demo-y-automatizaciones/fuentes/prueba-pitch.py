import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
ok=0;mal=[]
def t(n,c):
    global ok
    ok+=bool(c)
    if not c: mal.append(n)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':1366,'height':768}); pg=await c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
        await pg.goto(Path('../web/presentacion.html').resolve().as_uri()); act=lambda:pg.evaluate("document.querySelector('.lam.on').id"); pos=lambda:pg.inner_text('#pos'); K=pg.keyboard.press
        t('1 de 10',await pos()=='1 de 10'); await K('ArrowRight'); t('avanza',await act()=='d2'); await pg.click('#sube'); t('persianas 0',await pg.inner_text('#nb')=='0')
        await K('ArrowRight'); await pg.fill('#ia','10'); t('300 €',await pg.inner_text('#tot')=='300 €'); await pg.fill('#ia','40'); await pg.evaluate('document.activeElement.blur()')
        await K('ArrowRight')
        for i in range(3): await pg.click(f'.tarj[data-i="{i}"]')
        t('sin avisos','Ningún' in await pg.inner_text('#avisos')); await pg.evaluate('document.activeElement.blur()')
        for _ in range(9): await K('ArrowRight')
        t('tope final',await act()=='d10'); await K('n'); t('notas','abiertos' in await pg.inner_text('#notas')); await pg.click('#v3'); t('6 cortas',await pos()=='5 de 5')
        v=[]; await pg.evaluate('document.activeElement.blur()')
        for _ in range(5): v.append(await act()); await K('ArrowLeft')
        t('orden corto',v==['d10','d7','d4','d2','d1']); await pg.click('#tema2'); t('noche',await pg.evaluate('document.documentElement.dataset.tema')=='noche')
        async with c.expect_page() as q: await pg.click('#bv')
        w=await q.value; await pg.evaluate('document.activeElement.blur()'); await K('ArrowRight'); t('ventana sigue','Problema' in await w.inner_text('body')); await w.close(); t('errores',not er); await pg.click('#tema2')
        for f,o,kw in [('presentacion.html','presentacion',dict(width='1600px',height='900px')),('hoja-comercial.html','hoja-comercial',dict(format='A4'))]:
            for tm in ('dia','noche'):
                await pg.set_viewport_size({'width':1600,'height':958}); await pg.goto(Path('../web/'+f).resolve().as_uri()); await pg.evaluate(f"document.documentElement.dataset.tema='{tm}';document.querySelector('#malla')?.classList.add('r')"); await pg.wait_for_timeout(1500); await pg.pdf(path=f"../web/{o}-{'claro' if tm=='dia' else 'oscuro'}.pdf",print_background=True,prefer_css_page_size=True,**kw)
        await b.close()
    print(ok,'correctas; fallos',mal)
asyncio.run(m())
