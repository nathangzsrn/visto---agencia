"""Monta el paquete completo. python3 montar.py [--nombre VISTO] [--salida DIR] [--pdf]
Necesita: pip install fonttools brotli markdown  (y playwright solo para --pdf)."""
import argparse,shutil,subprocess,sys,tempfile,re
from pathlib import Path
a=argparse.ArgumentParser(); a.add_argument('--nombre',default='VISTO'); a.add_argument('--salida',required=True); a.add_argument('--pdf',action='store_true'); a=a.parse_args()
N=a.nombre.strip(); assert re.fullmatch(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ ]{2,18}",N),'Nombre: solo letras y espacios, de 2 a 18'
yo=Path(__file__).resolve().parent; T=Path(tempfile.mkdtemp()); S=T/'src'; shutil.copytree(yo,S,ignore=shutil.ignore_patterns('__pycache__','estaticos')); [(T/d).mkdir() for d in('marca','web','pruebas')]
for f in (yo/'estaticos').glob('*'): shutil.copy(f,T/'marca')
if N!='VISTO':
    for f in [*S.rglob('*.html'),*S.rglob('*.md'),*S.glob('*.js*'),S/'manual.py',S/'marca.py',S/'dossier.py',*(T/'marca').glob('*.html')]:
        s=f.read_text(encoding='utf8').replace('VISTO',N)
        if f.name=='marca.py': s=s.replace("word('visto'",f"word({N.lower()!r}")
        f.write_text(s,encoding='utf8')
def ej(x):
    p=subprocess.run([sys.executable,x],cwd=S,capture_output=True,text=True)
    if p.returncode: sys.exit(x+'\n'+p.stderr)
for x in ['marca.py','construir.py','manual.py','piezas.py','dossier.py']: ej(x)
if a.pdf: ej('exportar.py'); ej('prueba-pitch.py')
O=Path(a.salida); 
if O.exists(): sys.exit('La carpeta de salida ya existe')
def c(d,*fs):
    (O/d).mkdir(parents=True,exist_ok=True)
    for f in fs: shutil.copy(f,O/d)
t=S/'textos'; w=T/'web'
shutil.copytree(T/'marca',O/'00-bases/marca'); c('00-bases',t/'checklist-legal.md'); c('02-investigacion-negocios',t/'validacion-prospectos.md',S/'plantilla_prospectos.csv',S/'puntuar_prospectos.py',S/'prueba_ficticia.csv')
c('03-oferta-y-ventas',*w.glob('hoja-comercial*'),*w.glob('presentacion*'),t/'notas-orador.md',t/'oferta-final.md',t/'textos-no-enviar.md',t/'diagnostico-demo-objeciones.md')
c('04-demo-y-automatizaciones/web',w/'index.html'); c('04-demo-y-automatizaciones',S/'resultado_prueba40.csv'); shutil.copytree(yo,O/'04-demo-y-automatizaciones/fuentes',ignore=shutil.ignore_patterns('__pycache__'))
c('06-decisiones',*[t/f for f in('decisiones-nathan.md','plan-enero.md','pivotes-y-riesgos.md','007-nombre-visto.md','008-revision-visual.md')]); c('.',w/'carpeta.html'); shutil.copy(t/'indice.md',O/'LEEME.md'); print('Listo:',O)
