"""Monta pitch (presentacion) y hoja comercial reutilizando dibujos y estilos de la web."""
import re,json,base64
r=lambda p:open(p,encoding='utf8').read(); W=r('../web/index.html'); P=r('pagina.html')
css=re.search(r'<style>(.*?)</style>',W,re.S).group(1)
css=re.sub(r'@media print\{body>.*?\n','',css)
# los tamanos no deben depender de la pantalla del que presenta
sinmovil=re.sub(r'@media\(max-width:\d+px\)\{(?:[^{}]|\{[^{}]*\})*\}','',css)
g=lambda pat:re.search(pat,P,re.S).group(0)
X={'LUNA':g(r'<svg class="luna".*?</svg>'),'SIERRA':g(r'<svg class="sierra".*?</svg>'),'METRO':g(r'<svg class="metro".*?</svg>'),'PLANTA':g(r'<svg class="planta".*?</svg>'),
 'SEMANA':g(r'<div class="semana">.*?</div>\n</div></section>').rsplit('\n</div></section>',1)[0],
 'PERFIL':g(r'<svg viewBox="0 0 460 560".*?</svg>'),'MESA':g(r'<svg viewBox="0 0 420 330".*?</svg>'),
 'LOGO_DIA':r('../marca/logo-horizontal-color.svg').strip(),'LOGO_CIELO':r('../marca/logo-horizontal-cielo.svg').strip(),'LOGO_NOCHE':r('../marca/logo-horizontal-noche.svg').strip(),'FAVICON':base64.b64encode(open('../marca/favicon.svg','rb').read()).decode()}
notas=json.loads(r('notas.json')); assert sum(n['t10'] for n in notas)==600 and sum(n['t3'] for n in notas)==180
marca='<span class="marca"><span class="dia">'+X['LOGO_DIA']+'</span><span class="noche">'+X['LOGO_NOCHE']+'</span></span>'
def monta(src,out,js=''):
    h=r(src)
    if src=='pitch.html': h=re.sub(r'(<section class="lam[^>]*id="d(?:2|3|4|5|6|7|8|9)">)',lambda m:m.group(1)+(marca if m.group(1)[-4:-2] not in('d2','d6','d9') else ''),h)
    for k,v in {**X,'CSS':sinmovil,'JS':js}.items(): h=h.replace('{{'+k+'}}',v)
    assert '{{' not in h,re.findall(r'\{\{\w+',h); assert not re.search(r'(?:src|href)="https?:',h)
    open('../web/'+out,'w',encoding='utf8').write(h); print(out,len(h)//1024,'KB')
monta('pitch.html','presentacion.html',r('pitch.js').replace('{{NOTAS}}',json.dumps(notas,ensure_ascii=False)))
monta('hoja-comercial.html','hoja-comercial.html')
md='# Notas del orador\n\nLas indicaciones entre corchetes no se dicen. En la presentación: tecla N para verlas.\n\n'
for m,t in((3,'Versión de 3 minutos'),(10,'Versión de 10 minutos')):
    md+=f'## {t}\n\n| Hasta | Diapositiva | Qué decir |\n|---|---|---|\n'; a=0
    for i,n in enumerate(notas,1):
        if n[f't{m}']: a+=n[f't{m}']; md+=f"| {a//60}:{a%60:02} | {i}. {n['n']} | {n[f'n{m}']} |\n"
    md+='\n'
import os; os.makedirs('textos',exist_ok=True); open('textos/notas-orador.md','w',encoding='utf8').write(md)
