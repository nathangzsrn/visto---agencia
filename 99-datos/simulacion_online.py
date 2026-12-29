import json, random, statistics
random.seed(20261228)
# Decision model, not measured frequencies. Scores are priors for Nathan:
# 18, studying, unknown hours, online-only, Alcobendas/Madrid base, AI video base, Muse manager.
models = {
 "Seguimiento presupuestos cocinas/ventanas online": dict(first=.30, ticket=290, recur=247, close=.16, deliver=6, scale=.82, legal=.62, trust=.48),
 "Anuncios cortos IA ecommerce DTC": dict(first=.34, ticket=490, recur=990, close=.14, deliver=7, scale=.78, legal=.82, trust=.62),
 "Sistema comercial clínicas dentales/estéticas online": dict(first=.27, ticket=490, recur=497, close=.13, deliver=8, scale=.84, legal=.58, trust=.45),
 "Sistema comercial inmobiliarias online": dict(first=.26, ticket=490, recur=497, close=.12, deliver=7, scale=.80, legal=.66, trust=.46),
 "Automatización IA para negocios online/agencias": dict(first=.24, ticket=750, recur=497, close=.11, deliver=9, scale=.88, legal=.78, trust=.42),
 "Reactivación leads academias/formación online": dict(first=.25, ticket=390, recur=397, close=.13, deliver=6, scale=.74, legal=.60, trust=.50),
 "Freelance especializado productizado": dict(first=.38, ticket=600, recur=0, close=.18, deliver=10, scale=.35, legal=.90, trust=.58),
 "Micro-SaaS vertical": dict(first=.08, ticket=49, recur=49, close=.05, deliver=12, scale=.96, legal=.82, trust=.35),
}
rows=[]
for name,p in models.items():
    vals=[]
    for _ in range(80000):
        hours=random.choice([5,7,10,12,15])
        consistency=random.betavariate(5,3)
        sales=random.betavariate(3,4)
        skill=random.betavariate(4,3)
        reach=min(1.6,(hours/10)*consistency*1.7)
        p_first=max(.01,min(.85,p['first']*reach*(.55+sales)*(.7+skill*.6)*(.65+p['trust']*.7)))
        first=random.random()<p_first
        clients=0
        if first:
            clients=1+sum(random.random()<p['close']*reach for _ in range(12))
            clients=min(clients, max(1,int(hours*2.2//max(1,p['deliver']/2))))
        monthly=clients*p['recur']*(.75+random.random()*.5) if p['recur'] else clients*p['ticket']*.45
        asset=p['scale']*clients*18
        score=(45 if first else 0)+min(35,monthly/90)+asset-((1-p['legal'])*8)
        vals.append((first,monthly,score,clients))
    rows.append({
      'modelo':name,
      'prob_primer_cobro_60d':round(statistics.mean(v[0] for v in vals),3),
      'prob_1000_mes_12':round(statistics.mean(v[1]>1000 for v in vals),3),
      'prob_3000_mes_12':round(statistics.mean(v[1]>3000 for v in vals),3),
      'score':round(statistics.mean(v[2] for v in vals),1),
      'clientes_medios_si_funciona':round(statistics.mean(v[3] for v in vals if v[0]),2)
    })
rows.sort(key=lambda x:x['score'],reverse=True)
print(json.dumps(rows,indent=2,ensure_ascii=False))
with open('/home/hatch/workspace/agencia/99-datos/resultados_online.json','w') as f: json.dump(rows,f,indent=2,ensure_ascii=False)
