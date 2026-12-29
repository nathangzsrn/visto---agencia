import asyncio
from playwright.async_api import async_playwright
M='../marca/'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        for n,ss in {'icono-app-dia':[512,192,180],'icono-app-noche':[512],'avatar-dia':[512],'avatar-noche':[512],'favicon':[32,48],'simbolo-color':[96,512]}.items():
            for s in ss:
                await pg.set_viewport_size({'width':s,'height':s}); await pg.set_content(f'<style>*{{margin:0}}svg{{width:{s}px;height:{s}px;display:block}}</style>'+open(M+n+'.svg').read()); await pg.screenshot(path=f'{M}{n}-{s}.png',omit_background=True)
        await pg.set_viewport_size({'width':1200,'height':900}); await pg.emulate_media(reduced_motion='reduce',color_scheme='light'); await pg.goto(''+__import__('pathlib').Path('../web/index.html').resolve().as_uri()+''); await pg.add_style_tag(content='.barra,.acciones,.objetos{display:none!important}.portada{height:630px!important;min-height:0!important}.mensaje{padding-top:120px!important}'); await pg.screenshot(path=M+'imagen-compartir-1200x630.png',clip=dict(x=0,y=0,width=1200,height=630))
        await pg.set_viewport_size({'width':1240,'height':900}); await pg.goto(__import__('pathlib').Path(M+'identidad.html').resolve().as_uri()); await pg.wait_for_timeout(400); await pg.screenshot(path='../pruebas/manual.png',full_page=True); await b.close()
asyncio.run(m())
