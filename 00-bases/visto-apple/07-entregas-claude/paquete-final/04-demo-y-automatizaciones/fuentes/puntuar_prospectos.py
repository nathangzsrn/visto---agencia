"""Puntua prospectos (0-100). Uso: python3 puntuar_prospectos.py prospectos.csv
si/no/nv: 'nv' (no verificado) suma 0 y baja la confianza. No requiere instalar nada."""
import csv, sys
SN={'encaje_residencial':15,'independiente':10,'exposicion':10,'telefono_empresa_publicado':10,'anuncios_activos':10,'sin_plazo_respuesta':5,'adherida_renove':5,'capacidad_60_dias':5}
EXC={'franquicia_central':'franquicia','no_admite_trabajos':'saturada','inactiva':'inactiva','oposicion_registrada':'oposicion'}
def num(x):
    x=(x or '').strip().lower()
    return None if x in('','nv') else int(x)
def evalua(r):
    t=0;ver=0
    for c,p in SN.items():
        v=(r.get(c) or 'nv').strip().lower()
        if v not in('si','no','nv'): raise ValueError(f"{r.get('id')}: {c}='{v}' debe ser si/no/nv")
        ver+=v!='nv'; t+=p*(v=='si')
    n=num(r.get('resenas_12m')); q=num(r.get('quejas_respuesta_12m'))
    if n is not None: ver+=1; t+=15 if n>=12 else 10 if n>=5 else 5 if n>=1 else 0
    if q is not None: ver+=1; t+=15 if q>=2 else 8 if q==1 else 0
    if (r.get('software_seguimiento_visible') or '').lower()=='si': t-=5
    if (num(r.get('quejas_retraso_12m')) or 0)>=2: t-=10
    t=max(t,0); conf=round(100*ver/10)
    for c,m in EXC.items():
        if (r.get(c) or '').strip().lower()=='si': return t,conf,'DESCARTAR',m
    if (r.get('telefono_empresa_publicado') or '').lower()=='no': return t,conf,'DESCARTAR','sin via legal de contacto'
    if conf<70: return t,conf,'INCOMPLETO','faltan datos'
    return t,conf,('A' if t>=70 else 'B' if t>=55 else 'C' if t>=40 else 'DESCARTAR'),''
if __name__=='__main__':
    f=sys.argv[1]; rows=list(csv.DictReader(open(f,encoding='utf-8-sig')))
    for r in rows: r['puntos'],r['confianza_pct'],r['clase'],r['motivo']=evalua(r)
    if rows:
        with open('prospectos_puntuados.csv','w',newline='',encoding='utf-8') as o:
            w=csv.DictWriter(o,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
        for r in rows: print(r['id'],r['puntos'],f"{r['confianza_pct']}%",r['clase'],r['motivo'])
