"""Genera los SVG de marca VISTO. El texto se convierte en trazados (Onest, licencia OFL)."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import os
F='onest.woff2'; O='../marca/'
f=instantiateVariableFont(TTFont(F),{'wght':700}); gs=f.getGlyphSet(); cm=f.getBestCmap(); upm=f['head'].unitsPerEm
def word(txt,size,x,y,track=-.018):
    s=size/upm; d=''; dot=None
    for ch in txt:
        g=cm[0x131] if ch=='i' and 0x131 in cm else cm[ord(ch)]
        p=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')); gs[g].draw(TransformPen(p,(s,0,0,-s,x,y))); d+=p.getCommands()
        if ch=='i':
            b=BoundsPen(gs); gs[g].draw(b); dot=(x+s*(b.bounds[0]+b.bounds[2])/2,b.bounds[3]*s)
        x+=gs[g].width*s+track*size
    return d,x,dot
# Simbolo 64x64: dos hojas de ventana abiertas (marco + vidrio) que forman una V y un visto
HI='M7 22 L29 37.5 V59 L7 43.5 Z'; HD='M35 37.5 L57 7 V28.5 L35 59 Z'
VI='M11.6 29.6 L24.4 38.6 V51.4 L11.6 42.4 Z'; VD='M39.6 39.8 L52.4 22 V27.4 L39.6 45.2 Z'
VD='M39.6 38.9 L52.4 21.2 V27.1 L39.6 44.8 Z'
def simbolo(a,b,va,vb):
    j='stroke-width="3" stroke-linejoin="round"'
    c=lambda f,v:f'<path d="{v}" fill="{f}" stroke="{f}" stroke-width="1.2" stroke-linejoin="round"/>' if f else ''
    if va is None: # mono: el vidrio es un hueco
        h=lambda o,v:f'<path fill-rule="evenodd" d="{o} {v}" fill="{a}"/>'
        return h('M7 20.4 L30.4 36.9 V61.2 L7 44.7 Z',VI)+h('M33.6 36.9 L57 4.5 V28.9 L33.6 61.2 Z',VD)
    return f'<path d="{HI}" fill="{a}" stroke="{a}" {j}/><path d="{HD}" fill="{b}" stroke="{b}" {j}/>'+c(va,VI)+c(vb,VD)
def svg(w,h,c,vb=None,t='VISTO'): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}" role="img" aria-label="{t}">{c}</svg>\n'
TINTA,AZUL,CIELO,SOLC,LUNA,NIEVE,NOCHE='#0D2B4B','#0B62B8','#5DB1EE','#FFC23C','#F6E7BC','#F2F8FE','#07162C'
PAL={'color':((CIELO,AZUL,'#D3ECFC','#8CC8F5'),SOLC,TINTA),'cielo':(('#FFFFFF',AZUL,'#8CC8F5','#8CC8F5'),SOLC,TINTA),'noche':(('#8CC8F5',NIEVE,'#1F4675','#5E9BD6'),LUNA,NIEVE),'mono-tinta':((TINTA,TINTA,None,None),TINTA,TINTA),'mono-blanco':(('#FFFFFF','#FFFFFF',None,None),'#FFFFFF','#FFFFFF')}
os.makedirs(O,exist_ok=True)
for n,(q,s,t) in PAL.items():
    d,x,dot=word('visto',56,76,50); hd=50-dot[1]-8.4 if dot else 0
    w=round(x+4)
    open(f'{O}logo-horizontal-{n}.svg','w').write(svg(w,64,simbolo(*q)+f'<path d="{d}" fill="{t}"/>'+(f'<circle cx="{dot[0]:.2f}" cy="{hd:.2f}" r="5.1" fill="{s}"/>' if dot else '')))
    d,x,dot=word('visto',40,0,0); z=min(40,40*132/x); W=x*z/40; ox=(140-W)/2
    d,x,dot=word('visto',z,ox,122)
    open(f'{O}logo-vertical-{n}.svg','w').write(svg(140,136,f'<g transform="translate(26 0) scale(1.375)">{simbolo(*q)}</g><path d="{d}" fill="{t}"/>'+(f'<circle cx="{dot[0]:.2f}" cy="{122-dot[1]-z*.15:.2f}" r="{z*.0925:.2f}" fill="{s}"/>' if dot else '')))
    open(f'{O}simbolo-{n}.svg','w').write(svg(64,64,simbolo(*q)))
sc='<g transform="translate({0} {0}) scale({1})">'
def icono(dia,r):
    g=('#2F8FE0','#A9DAF8') if dia else ('#07162C','#234A78')
    q=('#E3F3FE','#FFFFFF','#7CC0F2','#58AAEA') if dia else ('#8CC8F5','#F2F8FE','#234A78','#4C86C0'); i='d' if dia else 'n'
    st='' if dia else ''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#fff" opacity=".8"/>' for x,y,q in [(90,96,4),(150,60,2.6),(215,120,3),(395,330,3),(440,250,2.4),(120,440,3),(330,70,2.4),(60,210,2.6)])
    return svg(512,512,f'<defs><linearGradient id="cielo-{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{g[0]}"/><stop offset="1" stop-color="{g[1]}"/></linearGradient></defs><rect width="512" height="512" rx="{r}" fill="url(#cielo-{i})"/>{st}'+sc.format(88,5.25)+simbolo(*q)+'</g>')
open(O+'icono-app-dia.svg','w').write(icono(1,116)); open(O+'icono-app-noche.svg','w').write(icono(0,116))
open(O+'avatar-dia.svg','w').write(icono(1,256)); open(O+'avatar-noche.svg','w').write(icono(0,256))
# favicon: sin detalle, piezas mas gruesas
open(O+'favicon.svg','w').write(svg(32,32,'<rect width="32" height="32" rx="7" fill="#0B62B8"/><path fill="#A9DAF8" d="M5 11.5 14.8 18.4V28L5 21.1Z"/><path fill="#fff" d="M17.2 18.4 27 4.8V14.4L17.2 28Z"/>'))
# construccion
grid=''.join(f'<path d="M{i} 0V64M0 {i}H64" stroke="#0B62B8" stroke-width=".12" opacity=".5"/>' for i in range(0,65,4))
open(O+'construccion.svg','w').write(svg(640,640,grid+simbolo(CIELO,AZUL,'#D3ECFC','#8CC8F5')+'<path d="M32 0V64" stroke="#C2452D" stroke-width=".25" stroke-dasharray="1 1"/><path d="M7 43.5V61M57 28.5V61" stroke="#C2452D" stroke-width=".2"/><path d="M35 37.5 57 7M7 22 29 37.5" stroke="#C2452D" stroke-width=".25"/>','0 0 64 64','Construcción del símbolo'))
print(len(os.listdir(O)),'archivos de marca')
