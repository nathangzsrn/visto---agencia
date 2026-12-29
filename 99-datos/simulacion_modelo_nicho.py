import json, math
import numpy as np
rng=np.random.default_rng(20271228)
N=60000
# Escenarios de fundador comunes a todas las combinaciones: Nathan, 18, grado superior, días liados.
# Horas, constancia, ventas, técnica, vídeo, marketing, capital, red e inglés varían por escenario.
hours=np.clip(rng.triangular(6,12,20,N),4,24)
consistency=rng.beta(2.2,1.6,N)
sales=np.clip(rng.normal(.45,.18,N),0,1)
tech=np.clip(rng.normal(.55,.20,N),0,1)
video=np.clip(rng.normal(.75,.15,N),0,1)      # base demostrada: sistema de vídeos con IA
marketing=np.clip(rng.normal(.50,.18,N),0,1)
capital=rng.lognormal(math.log(600),.8,N)     # capital no declarado: supuesto bajo-moderado
network=np.clip(rng.normal(.30,.18,N),0,1)
english=np.clip(rng.normal(.55,.20,N),0,1)
skills={'sales':sales,'tech':tech,'video':video,'marketing':marketing,'network':network,'english':english}

# modelo: p tracción, facturación mediana mes12 si tracción, sigma, margen, pérdida si falla,
# meses hasta primer ingreso, techo facturación, activo largo plazo /10, capital necesario, dependencias
models={
 'Servicio B2B productizado (automatización/captación/citas)':(.38,3500,.75,.78,600,2,25000,8.5,500,{'sales':.35,'tech':.35,'marketing':.15,'network':.15}),
 'Agencia de creatividades y anuncios cortos con IA':(.34,3800,.85,.72,700,2,40000,7.5,600,{'sales':.30,'video':.40,'marketing':.30}),
 'Agencia especializada con retainer (ads/email/CRO)':(.32,4000,.80,.65,700,3,40000,8.0,700,{'sales':.35,'marketing':.45,'tech':.20}),
 'Freelance especializado de alto ticket':(.45,2200,.65,.88,300,2,12000,4.0,300,{'sales':.30,'tech':.35,'video':.15,'marketing':.20}),
 'Generación de leads/citas alto ticket':(.30,3000,.90,.70,800,2,30000,7.0,900,{'sales':.45,'marketing':.35,'tech':.20}),
 'Diseño web productizado por nicho':(.35,1800,.70,.75,400,2,15000,5.0,300,{'sales':.35,'tech':.35,'marketing':.30}),
 'SMMA / contenido orgánico para negocios':(.25,1800,.80,.65,500,2,20000,5.0,400,{'sales':.35,'video':.35,'marketing':.30}),
 'Micro-SaaS / herramienta vertical':(.16,2500,1.25,.85,1200,6,100000,10.0,1000,{'tech':.50,'sales':.25,'marketing':.25}),
 'Infoproducto/comunidad':(.12,2000,1.20,.85,600,5,50000,8.0,500,{'marketing':.40,'video':.25,'sales':.35}),
 'Ecommerce marca propia (DTC)':(.14,6000,1.10,.18,4000,4,100000,8.0,3500,{'marketing':.40,'video':.25,'sales':.15,'tech':.20}),
 'Contenido faceless / YouTube':(.14,1000,1.35,.80,600,6,100000,8.5,500,{'video':.55,'marketing':.25,'english':.20}),
 'Afiliación / SEO / newsletter':(.15,900,1.20,.85,500,7,50000,7.0,400,{'marketing':.45,'tech':.25,'english':.30}),
 'Plantillas y productos digitales':(.20,700,1.00,.90,200,4,20000,6.0,200,{'tech':.35,'marketing':.40,'video':.25}),
 'Dropshipping':(.08,4000,1.20,.12,2500,2,80000,4.0,1500,{'marketing':.45,'video':.30,'tech':.25}),
}
# nicho: multiplicador tracción, facturación, activo largo plazo
niches={
 'Reformas e instalaciones':(1.18,1.15,1.10),
 'Clínicas dentales/estéticas':(1.12,1.20,1.05),
 'Inmobiliarias':(1.08,1.15,1.00),
 'Ecommerce DTC':(1.05,1.20,1.10),
 'Apps y software':(.92,1.45,1.20),
 'Coaches y formación':(1.00,1.10,1.00),
 'Creadores y podcasters':(1.05,.85,.95),
 'Restaurantes y hostelería':(1.05,.65,.80),
 'Talleres y automoción':(1.02,.85,.90),
 'Abogados y despachos':(.88,1.35,1.05),
 'Gimnasios y fitness':(1.00,.80,.90),
 'Academias':(1.02,.95,.95),
 'Mascotas':(.98,.90,.95),
 'Belleza':(1.03,.75,.85),
}
syn={
 ('Agencia de creatividades y anuncios cortos con IA','Ecommerce DTC'):(1.30,1.25),
 ('Agencia de creatividades y anuncios cortos con IA','Apps y software'):(1.25,1.35),
 ('Agencia de creatividades y anuncios cortos con IA','Coaches y formación'):(1.15,1.10),
 ('Agencia de creatividades y anuncios cortos con IA','Creadores y podcasters'):(1.20,.90),
 ('Servicio B2B productizado (automatización/captación/citas)','Reformas e instalaciones'):(1.25,1.15),
 ('Servicio B2B productizado (automatización/captación/citas)','Clínicas dentales/estéticas'):(1.20,1.20),
 ('Servicio B2B productizado (automatización/captación/citas)','Inmobiliarias'):(1.18,1.15),
 ('Servicio B2B productizado (automatización/captación/citas)','Talleres y automoción'):(1.12,1.00),
 ('Generación de leads/citas alto ticket','Reformas e instalaciones'):(1.20,1.20),
 ('Generación de leads/citas alto ticket','Clínicas dentales/estéticas'):(1.15,1.20),
 ('Generación de leads/citas alto ticket','Inmobiliarias'):(1.20,1.15),
 ('Generación de leads/citas alto ticket','Abogados y despachos'):(1.10,1.30),
 ('Agencia especializada con retainer (ads/email/CRO)','Ecommerce DTC'):(1.20,1.25),
 ('Agencia especializada con retainer (ads/email/CRO)','Apps y software'):(1.10,1.40),
 ('SMMA / contenido orgánico para negocios','Restaurantes y hostelería'):(1.15,.80),
 ('SMMA / contenido orgánico para negocios','Belleza'):(1.15,.85),
 ('Diseño web productizado por nicho','Reformas e instalaciones'):(1.15,1.00),
 ('Diseño web productizado por nicho','Clínicas dentales/estéticas'):(1.10,1.10),
 ('Micro-SaaS / herramienta vertical','Reformas e instalaciones'):(1.15,1.10),
 ('Micro-SaaS / herramienta vertical','Clínicas dentales/estéticas'):(1.05,1.20),
 ('Infoproducto/comunidad','Coaches y formación'):(1.15,1.10),
 ('Freelance especializado de alto ticket','Apps y software'):(1.10,1.30),
 ('Ecommerce marca propia (DTC)','Mascotas'):(1.15,1.10),
 ('Ecommerce marca propia (DTC)','Belleza'):(1.10,1.10),
 ('Contenido faceless / YouTube','Ecommerce DTC'):(1.10,1.10),
 ('Servicio B2B productizado (automatización/captación/citas)','Restaurantes y hostelería'):(.85,.75),
 ('Generación de leads/citas alto ticket','Restaurantes y hostelería'):(.70,.70),
 ('Agencia de creatividades y anuncios cortos con IA','Abogados y despachos'):(.70,.80),
 ('SMMA / contenido orgánico para negocios','Abogados y despachos'):(.70,.90),
}
rows=[]
for m,(p,med,sigma,margin,loss,first,cap,asset,capneed,deps) in models.items():
    skill=sum(skills[k]*w for k,w in deps.items())/sum(deps.values())
    cap_factor=np.where(capital>=capneed,1.05,np.maximum(.40,np.sqrt(capital/capneed)))
    founder=(0.55+0.90*skill)*(hours/12)**0.35*(0.60+0.80*consistency)*cap_factor
    rev_founder=(0.70+0.60*skill)*(hours/12)**0.25
    for n,(nt,nr,na) in niches.items():
        st,sr=syn.get((m,n),(1.0,1.0))
        pp=np.clip(0.62*p*nt*st*founder,.005,.88)  # calibración conservadora: primera empresa, sin red ni casos
        traction=rng.random(N)<pp
        median_rev=0.88*med*nr*sr*rev_founder
        rev=np.minimum(cap,rng.lognormal(np.log(np.maximum(median_rev,50)),sigma,N))
        profit=np.where(traction,rev*margin-rng.uniform(30,180,N),-np.minimum(loss,capital+loss*.35)/12*rng.uniform(.4,1.4,N))
        months_first=np.where(traction,first*rng.lognormal(0,.45,N)/(0.55+0.9*consistency),999)
        p_first90=float(np.mean(months_first<=3)); p1=float(np.mean(profit>1000)); p3=float(np.mean(profit>3000)); p10=float(np.mean(profit>10000))
        ev=float(np.mean(profit)); capped=float(np.mean(np.minimum(profit,10000))); ploss=float(np.mean(profit<0))
        asset_score=min(10,asset*na)
        score=30*p1+25*p3+8*p10+max(min(capped,2500),-2500)/2500*12+12*p_first90+asset_score/10*10-4*ploss
        rows.append(dict(model=m,niche=n,score=round(score,2),prob_first_income_90d=round(p_first90,3),
            prob_profit_1000=round(p1,3),prob_profit_3000=round(p3,3),prob_profit_10000=round(p10,3),
            expected_monthly_profit=round(ev),capped_expected=round(capped),prob_loss=round(ploss,3),asset_score=round(asset_score,1)))
rows.sort(key=lambda r:r['score'],reverse=True)
for i,r in enumerate(rows,1): r['rank']=i
with open('/home/hatch/workspace/agencia/resultados_modelo_nicho.json','w') as f: json.dump(rows,f,ensure_ascii=False,indent=2)
print(f"Combinaciones: {len(rows)} | escenarios por combinación: {N} | total: {len(rows)*N:,}")
print("\nTOP 30")
for r in rows[:30]: print(r['rank'],r['model'],'×',r['niche'],'| score',r['score'],'| 1er ingreso90d',r['prob_first_income_90d'],'| >1k',r['prob_profit_1000'],'| >3k',r['prob_profit_3000'],'| EV',r['expected_monthly_profit'],'| activo',r['asset_score'])
print("\nBOTTOM 15")
for r in rows[-15:]: print(r['rank'],r['model'],'×',r['niche'],'| score',r['score'],'| >1k',r['prob_profit_1000'],'| EV',r['expected_monthly_profit'])
print("\nMEJOR NICHO POR MODELO")
for m in models:
    best=max([r for r in rows if r['model']==m],key=lambda r:r['score'])
    print(m,'=>',best['niche'],'score',best['score'],'rank global',best['rank'])
print("\nMEJOR MODELO POR NICHO")
for n in niches:
    best=max([r for r in rows if r['niche']==n],key=lambda r:r['score'])
    print(n,'=>',best['model'],'score',best['score'],'rank global',best['rank'])
