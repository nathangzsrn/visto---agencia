"""Une todo en web/index.html (un solo archivo, sin dependencias externas)."""
import base64,random,re
from urllib.parse import quote
b=lambda p:base64.b64encode(open(p,'rb').read()).decode(); r=lambda p:open(p,encoding='utf8').read()
rd=random.Random(5); st=''.join(f'<circle cx="{rd.uniform(0,900):.0f}" cy="{rd.uniform(0,600):.0f}" r="{rd.choice([.6,.7,.8,1,1.1,1.6]):.1f}" fill="{rd.choice(["#fff","#fff","#DCEBFF","#FFF0CF"])}" opacity="{rd.uniform(.35,1):.2f}"/>' for _ in range(120))
est=quote(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="600">{st}</svg>',safe="/:=' ")
css=r('estilo.css')
for k,v in {'FONT':b('onest.woff2'),**{f'N{i}':b(f'dia{i}.webp') for i in range(1,5)},**{f'M{i}':b(f'noche{i}.webp') for i in range(1,5)},'ESTRELLAS':est}.items(): css=css.replace('{{'+k+'}}',v)
h=r('pagina.html')
for k,v in {'CSS':css,'JS':r('app.js'),'FAVICON':b('../marca/favicon.svg'),'LOGO_DIA':r('../marca/logo-horizontal-color.svg').strip().replace('role="img" aria-label="VISTO"','aria-hidden="true"'),'LOGO_NOCHE':r('../marca/logo-horizontal-noche.svg').strip().replace('role="img" aria-label="VISTO"','aria-hidden="true"')}.items(): h=h.replace('{{'+k+'}}',v)
assert '{{' not in h
open('../web/index.html','w',encoding='utf8').write(h); print(round(len(h)/1024),'KB; URLs externas:',set(re.findall(r'(?:src|href)="(https?://[^"]+)',h)))
