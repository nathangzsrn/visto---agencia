#!/usr/bin/env python3
"""
Simulación Monte Carlo de nichos para una agencia de Nathan (18 años, grado superior,
Alcobendas/Madrid norte, online por defecto con presencial ocasional).

- 100.000 escenarios por nicho x 12 nichos, horizonte 24 meses.
- Rasgos de Nathan comunes entre nichos (números aleatorios comunes / comparación pareada):
  el mismo "Nathan simulado" prueba cada nicho, para que el ranking no sea ruido de muestreo.
- Las probabilidades son SUPUESTOS DE DECISIÓN conservadores, no promesas ni datos de mercado.
- Reproducible: semilla fija. Genera JSON + informe Markdown junto a este script.

Uso: python3 simulacion_gigante_nichos_20261228.py
"""
import json
import re
import math
import time
from pathlib import Path

import numpy as np

SEED = 20261228
N = 100_000          # escenarios por nicho
N_SENS = 30_000      # escenarios por nicho en contrafactuales de sensibilidad
MONTHS = 24
OUT_DIR = Path(__file__).resolve().parent
JSON_PATH = OUT_DIR / "resultados_gigante_nichos_20261228.json"
MD_PATH = OUT_DIR / "simulacion_gigante_nichos_20261228.md"

# ----------------------------------------------------------------------------
# Parámetros por nicho (supuestos conservadores, juicio experto, NO datos medidos)
# setup: fee inicial mediano EUR | retainer: ingreso mensual mediano por cliente activo
#   (en nichos de proyecto = equivalente mensual esperado de leads/citas/comisión)
# outreach_h: prospectos cualificados contactados por hora de venta
# reply/meeting/close: tasas base del embudo | cycle: meses medios hasta firmar/empezar
# churn: baja mensual por cliente | delivery/support: horas/mes por cliente
# competition/trust_age/online_fit/density/legal/large: índices 0-1
#   trust_age = penalización por tener 18 años sin historial
#   density = densidad de clientes potenciales Alcobendas/Madrid norte + Madrid
#   large = potencial de convertirse en empresa grande (TAM, repetibilidad, productización)
# ceiling: clientes simultáneos realistas en 24 meses (solo / equipo pequeño)
# pool: prospectos cualificados alcanzables (online España + Madrid norte) antes de agotar el mercado
# volatility: volatilidad mensual del ingreso por cliente (proyecto > retainer)
# seasonality: amplitud estacional 0-1 | margin: margen bruto tras herramientas/freelancers
# ----------------------------------------------------------------------------
NICHES = {
    "cocinas":            dict(setup=600,  retainer=900,  outreach_h=1.4, reply=0.062, meeting=0.35, close=0.12, cycle=1.5, churn=0.090, delivery=6.0, support=2.0, competition=0.65, trust_age=0.45, online_fit=0.55, density=0.55, legal=0.15, ceiling=18, large=0.45, volatility=0.45, seasonality=0.15, pool=1200, margin=0.82),
    "ventanas":           dict(setup=500,  retainer=700,  outreach_h=1.7, reply=0.062, meeting=0.38, close=0.13, cycle=1.2, churn=0.100, delivery=5.0, support=1.5, competition=0.60, trust_age=0.40, online_fit=0.55, density=0.60, legal=0.15, ceiling=20, large=0.40, volatility=0.45, seasonality=0.20, pool=1500, margin=0.82),
    "reformas_integrales":dict(setup=500,  retainer=800,  outreach_h=2.3, reply=0.055, meeting=0.40, close=0.11, cycle=1.0, churn=0.120, delivery=7.0, support=3.0, competition=0.75, trust_age=0.50, online_fit=0.50, density=0.85, legal=0.25, ceiling=22, large=0.50, volatility=0.50, seasonality=0.15, pool=4000, margin=0.78),
    "banos":              dict(setup=500,  retainer=750,  outreach_h=2.0, reply=0.055, meeting=0.38, close=0.12, cycle=1.1, churn=0.110, delivery=6.0, support=2.5, competition=0.70, trust_age=0.45, online_fit=0.50, density=0.70, legal=0.20, ceiling=20, large=0.42, volatility=0.48, seasonality=0.12, pool=2500, margin=0.80),
    "clima_solar_instalaciones": dict(setup=800, retainer=1100, outreach_h=1.7, reply=0.047, meeting=0.32, close=0.10, cycle=1.8, churn=0.090, delivery=7.0, support=2.0, competition=0.85, trust_age=0.55, online_fit=0.60, density=0.65, legal=0.45, ceiling=18, large=0.60, volatility=0.42, seasonality=0.30, pool=2000, margin=0.80),
    "clinicas_dentales":  dict(setup=900,  retainer=1200, outreach_h=2.0, reply=0.055, meeting=0.30, close=0.11, cycle=1.4, churn=0.060, delivery=6.0, support=1.5, competition=0.80, trust_age=0.50, online_fit=0.75, density=0.90, legal=0.50, ceiling=30, large=0.75, volatility=0.18, seasonality=0.10, pool=5000, margin=0.84),
    "clinicas_esteticas": dict(setup=900,  retainer=1300, outreach_h=2.0, reply=0.062, meeting=0.32, close=0.11, cycle=1.2, churn=0.090, delivery=6.0, support=2.0, competition=0.90, trust_age=0.45, online_fit=0.85, density=0.85, legal=0.60, ceiling=30, large=0.70, volatility=0.20, seasonality=0.15, pool=4000, margin=0.84),
    "inmobiliarias":      dict(setup=500,  retainer=650,  outreach_h=2.6, reply=0.062, meeting=0.42, close=0.13, cycle=0.8, churn=0.110, delivery=5.0, support=2.0, competition=0.75, trust_age=0.35, online_fit=0.70, density=0.90, legal=0.30, ceiling=35, large=0.65, volatility=0.25, seasonality=0.18, pool=6000, margin=0.82),
    "academias_formacion":dict(setup=500,  retainer=550,  outreach_h=2.3, reply=0.07, meeting=0.40, close=0.13, cycle=0.9, churn=0.105, delivery=5.0, support=1.5, competition=0.70, trust_age=0.30, online_fit=0.80, density=0.80, legal=0.25, ceiling=35, large=0.65, volatility=0.22, seasonality=0.35, pool=5000, margin=0.85),
    "talleres":           dict(setup=350,  retainer=400,  outreach_h=2.3, reply=0.055, meeting=0.45, close=0.14, cycle=0.6, churn=0.080, delivery=4.0, support=2.0, competition=0.45, trust_age=0.35, online_fit=0.40, density=0.85, legal=0.15, ceiling=40, large=0.45, volatility=0.20, seasonality=0.10, pool=5000, margin=0.85),
    "abogados_gestorias": dict(setup=1000, retainer=1100, outreach_h=1.7, reply=0.039, meeting=0.25, close=0.08, cycle=2.2, churn=0.045, delivery=6.0, support=1.5, competition=0.65, trust_age=0.75, online_fit=0.55, density=0.75, legal=0.80, ceiling=25, large=0.70, volatility=0.15, seasonality=0.08, pool=4000, margin=0.86),
    "ecommerce_saas_b2b": dict(setup=1200, retainer=1400, outreach_h=2.9, reply=0.039, meeting=0.30, close=0.09, cycle=1.6, churn=0.070, delivery=8.0, support=2.5, competition=0.90, trust_age=0.40, online_fit=1.00, density=0.10, legal=0.35, ceiling=40, large=1.00, volatility=0.22, seasonality=0.12, pool=30000, margin=0.83),
}
LABELS = {
    "cocinas": "Cocinas", "ventanas": "Ventanas",
    "reformas_integrales": "Reformas integrales", "banos": "Baños",
    "clima_solar_instalaciones": "Clima / solar / instalaciones",
    "clinicas_dentales": "Clínicas dentales", "clinicas_esteticas": "Clínicas estéticas",
    "inmobiliarias": "Inmobiliarias", "academias_formacion": "Academias / formación",
    "talleres": "Talleres", "abogados_gestorias": "Abogados / gestorías",
    "ecommerce_saas_b2b": "Ecommerce / SaaS B2B",
}


def sample_traits(n, rng):
    """Rasgos de Nathan por escenario (incertidumbre real, no un Nathan ideal)."""
    return dict(
        hours_week=np.clip(rng.lognormal(mean=math.log(12), sigma=0.42, size=n), 4, 30),
        consistency=rng.beta(5, 2.5, size=n),          # media ~0.67
        sales=rng.beta(3.5, 3.5, size=n),              # aptitud comercial inicial, media 0.5
        tech=rng.beta(4, 3, size=n),                   # aptitud técnica, media ~0.57
        capital=np.clip(rng.lognormal(mean=math.log(500), sigma=0.8, size=n), 0, 4000),
        network=rng.beta(2, 5, size=n),                # red local inicial baja, media ~0.29
        online=rng.beta(4, 3, size=n),                 # captación online, media ~0.57
    )


def simulate(name, p, traits, rng, overrides=None):
    """Simula 24 meses. overrides: dict de contrafactuales (ver SENSITIVITY)."""
    ov = overrides or {}
    n = len(traits["hours_week"])
    hours_week = traits["hours_week"] * ov.get("hours_mult", 1.0)
    consistency = np.clip(traits["consistency"] + ov.get("consistency_add", 0), 0.02, 1)
    sales_apt = np.clip(traits["sales"] + ov.get("sales_add", 0), 0.02, 0.98)
    tech = np.clip(traits["tech"] + ov.get("tech_add", 0), 0.02, 0.98)
    capital = np.maximum(traits["capital"], ov.get("capital_floor", 0))
    network = np.clip(traits["network"] + ov.get("network_add", 0), 0, 1)
    online_apt = np.clip(traits["online"] + ov.get("online_add", 0), 0.02, 0.98)
    trust_age = p["trust_age"] * ov.get("trust_mult", 1.0)
    online_fit = min(1.0, p["online_fit"] + ov.get("online_fit_add", 0))

    eff_hours_month = hours_week * 4.33 * (0.40 + 0.60 * consistency)
    # Ticket por escenario: dispersión lognormal (no todos cobran el mediano)
    retainer = p["retainer"] * rng.lognormal(0, 0.35, size=n) * ov.get("ticket_mult", 1.0)
    setup = p["setup"] * rng.lognormal(0, 0.30, size=n)
    churn_base = np.clip(p["churn"] * rng.lognormal(0, 0.30, size=n), 0.01, 0.35)
    capital_factor = 0.85 + 0.30 * np.minimum(capital, 2500) / 2500  # demo/ads/herramientas
    local_weight = p["density"] * (1 - 0.5 * online_fit)             # cuánto ayuda lo local
    # Presencial ocasional en Madrid norte reduce algo la penalización por edad en nichos locales
    trust_eff = trust_age * (1 - 0.25 * p["density"] * (1 - online_fit * 0.5))

    # Distribución de retraso del ciclo de venta (0..3 meses)
    k = np.arange(4)
    w = np.exp(-((k - p["cycle"]) ** 2) / (2 * 0.8 ** 2)); w = w / w.sum()

    clients = np.zeros(n, dtype=int)
    pending = np.zeros((n, 4), dtype=int)   # cierres que empiezan en 0..3 meses
    cum_clients = np.zeros(n)
    cum_meetings = np.zeros(n)
    cum_revenue = np.zeros(n)
    cum_profit = np.zeros(n)
    first_client_month = np.full(n, 99)
    quit = np.zeros(n, dtype=bool)
    quit_month = np.full(n, 99)
    mrr_hist = np.zeros((n, MONTHS))
    rev_hist = np.zeros((n, MONTHS))
    clients_hist = np.zeros((n, MONTHS))
    overload_months = np.zeros(n)
    cum_contacts = np.zeros(n)

    for month in range(1, MONTHS + 1):
        season = 1 + p["seasonality"] * math.sin(2 * math.pi * (month - 2) / 12)
        # --- clientes que empiezan este mes (de cierres anteriores) ---
        starting = pending[:, 0].copy()
        pending[:, :-1] = pending[:, 1:]; pending[:, -1] = 0
        clients = clients + starting
        cum_clients += starting
        newly = (starting > 0) & (first_client_month == 99)
        first_client_month[newly] = month

        # --- carga de entrega/soporte y horas de venta restantes ---
        hours_per_client = (p["delivery"] + p["support"]) * (1.25 - 0.50 * tech)
        delivery_load = clients * hours_per_client
        admin = 5 + 6 * p["legal"] + 0.4 * clients
        sales_hours = np.maximum(0, eff_hours_month - delivery_load - admin)
        sales_hours = np.where(quit, 0, sales_hours)
        overload = np.maximum(0, delivery_load + admin - eff_hours_month)
        overload_months += (overload > 0)

        # --- embudo de captación ---
        saturation = np.clip(1 - clients / (p["ceiling"] * 1.6), 0.15, 1)
        outreach_mult = (0.70 + 0.60 * online_apt * online_fit + 0.30 * network * local_weight)
        pool_factor = 1 / (1 + cum_contacts / p["pool"])  # agotamiento del pool alcanzable
        contacts = rng.poisson(np.maximum(0, sales_hours * p["outreach_h"] * outreach_mult * saturation * pool_factor))
        cum_contacts += contacts
        reply_p = np.clip(p["reply"] * season * (0.60 + 0.70 * online_apt * online_fit
                          + 0.35 * network * local_weight) * (1.15 - 0.30 * p["competition"])
                          * capital_factor, 0.001, 0.60)
        replies = rng.binomial(contacts, reply_p)
        meeting_p = np.clip(p["meeting"] * (0.70 + 0.50 * network * local_weight
                            + 0.30 * online_apt * online_fit), 0.001, 0.85)
        meetings = rng.binomial(replies, meeting_p)
        cum_meetings += meetings
        learning = np.minimum(0.35, 0.02 * cum_meetings)          # se aprende vendiendo
        proof = np.exp(-cum_clients / 4)                          # la prueba social diluye la edad
        close_p = np.clip(p["close"] * season
                          * (0.55 + 0.90 * sales_apt + learning)
                          * (0.80 + 0.40 * tech)                  # calidad de demo/entrega
                          * (1 - 0.50 * trust_eff * proof)
                          * (1.15 - 0.30 * p["competition"])
                          * capital_factor, 0.001, 0.45)
        closes = rng.binomial(meetings, close_p)
        # repartir cierres según ciclo de venta (binomiales secuenciales)
        remaining = closes.copy(); cum_w = 0.0
        for j in range(4):
            if j == 3:
                add = remaining
            else:
                pj = w[j] / max(1e-9, 1 - cum_w)
                add = rng.binomial(remaining, pj)
            pending[:, j] += add
            remaining = remaining - add; cum_w += w[j]

        # --- ingresos del mes ---
        price_growth = 1 + 0.15 * (cum_clients >= 3) + 0.10 * (cum_clients >= 8)
        mrr = clients * retainer * price_growth
        noise = rng.lognormal(-0.5 * p["volatility"] ** 2, p["volatility"], size=n)
        revenue = mrr * noise + starting * setup
        # --- costes: herramientas, freelance por sobrecarga, incidentes legales/datos ---
        tools = 60 + 18 * clients + 40 * p["legal"]
        freelance = overload * 20
        legal_incident = (rng.random(n) < p["legal"] * 0.010) * rng.lognormal(math.log(700), 0.7, size=n)
        costs = tools + freelance + legal_incident
        profit = revenue * p["margin"] - costs
        cum_revenue += revenue; cum_profit += profit
        mrr_hist[:, month - 1] = mrr; rev_hist[:, month - 1] = revenue
        clients_hist[:, month - 1] = clients

        # --- churn (sube con competencia, sobrecarga y abandono) ---
        churn_p = np.clip(churn_base * (0.80 + 0.50 * p["competition"])
                          * (1 + 0.8 * np.minimum(1, overload / np.maximum(1, eff_hours_month)))
                          * np.where(quit, 2.5, 1.0), 0, 0.60)
        clients = clients - rng.binomial(clients, churn_p)

        # --- abandono del proyecto (sin ingresos / burnout): riesgo real a los 18 estudiando ---
        if month >= 4:
            hazard = ((1 - consistency) * 0.05
                      + 0.06 * (cum_revenue < 500) * (month >= 6)
                      + 0.03 * (overload_months >= 3))
            newly_quit = (~quit) & (rng.random(n) < hazard)
            quit |= newly_quit; quit_month[newly_quit] = month

    return dict(first_client_month=first_client_month, mrr_hist=mrr_hist, rev_hist=rev_hist,
                clients_hist=clients_hist, cum_revenue=cum_revenue, cum_profit=cum_profit,
                quit=quit, eff_hours_month=eff_hours_month)


def pct(a, q):
    return float(np.percentile(a, q))


def metrics(name, p, r):
    mrr, fc = r["mrr_hist"], r["first_client_month"]
    def ever_ge(threshold, by_month):
        return float(np.mean(np.max(mrr[:, :by_month], axis=1) >= threshold))
    m = dict(
        niche=name, label=LABELS[name],
        p_first_client_m3=float(np.mean(fc <= 3)),
        p_first_client_m6=float(np.mean(fc <= 6)),
        p_never_client_24m=float(np.mean(fc == 99)),
        median_first_client_month=float(np.median(np.where(fc == 99, 25, fc))),
        p_mrr_1k_by_m6=ever_ge(1000, 6),
        p_mrr_3k_by_m12=ever_ge(3000, 12),
        p_mrr_5k_by_m12=ever_ge(5000, 12),
        p_mrr_5k_by_m24=ever_ge(5000, 24),
        p_mrr_10k_by_m24=ever_ge(10000, 24),
        mrr_m12_p10=pct(mrr[:, 11], 10), mrr_m12_median=pct(mrr[:, 11], 50), mrr_m12_p90=pct(mrr[:, 11], 90),
        mrr_m24_p10=pct(mrr[:, 23], 10), mrr_m24_median=pct(mrr[:, 23], 50),
        mrr_m24_p75=pct(mrr[:, 23], 75), mrr_m24_p90=pct(mrr[:, 23], 90),
        clients_m24_median=pct(r["clients_hist"][:, 23], 50),
        clients_m24_p90=pct(r["clients_hist"][:, 23], 90),
        cum_revenue_24m_median=pct(r["cum_revenue"], 50),
        cum_profit_24m_p10=pct(r["cum_profit"], 10),
        cum_profit_24m_median=pct(r["cum_profit"], 50),
        cum_profit_24m_p90=pct(r["cum_profit"], 90),
        p_quit_24m=float(np.mean(r["quit"])),
        large_company_potential=p["large"],
    )
    # Puntuación compuesta 0-100 con pesos declarados (velocidad + nivel + techo + suelo)
    m["score"] = round(100 * (
        0.10 * m["p_first_client_m3"]
        + 0.15 * m["p_mrr_1k_by_m6"]
        + 0.20 * m["p_mrr_3k_by_m12"]
        + 0.15 * m["p_mrr_5k_by_m24"]
        + 0.15 * min(m["mrr_m24_median"], 8000) / 8000
        + 0.10 * min(m["mrr_m24_p75"], 15000) / 15000
        + 0.05 * min(max(m["cum_profit_24m_median"], 0), 60000) / 60000
        + 0.05 * max(min(m["cum_profit_24m_p10"], 0), -10000) / 10000 + 0.05 * 0  # suelo: solo premia p10>=0
        + 0.05 * p["large"]
    ), 2)
    return m


SENSITIVITY = {
    "base": {},
    "horas_x1_6": dict(hours_mult=1.6),
    "ventas_fuertes": dict(sales_add=0.25),
    "constancia_alta": dict(consistency_add=0.25),
    "confianza_resuelta": dict(trust_mult=0.35),   # socio mayor / presencial / prueba social
    "online_excelente": dict(online_add=0.30, online_fit_add=0.15),
    "capital_3000": dict(capital_floor=3000),
    "red_local_fuerte": dict(network_add=0.40),
    "tecnico_fuerte": dict(tech_add=0.30),
    "ticket_x1_4": dict(ticket_mult=1.4),
}
SENS_LABELS = {
    "base": "Base", "horas_x1_6": "Horas semanales ×1,6", "ventas_fuertes": "Ventas fuertes (+0,25)",
    "constancia_alta": "Constancia alta (+0,25)", "confianza_resuelta": "Confianza/edad resuelta (penalización ×0,35)",
    "online_excelente": "Captación online excelente", "capital_3000": "Capital inicial 3.000 €",
    "red_local_fuerte": "Red local fuerte (+0,40)", "tecnico_fuerte": "Técnica fuerte (+0,30)",
    "ticket_x1_4": "Ticket ×1,4 (posicionamiento premium)",
}


def main():
    t0 = time.time()
    rng_traits = np.random.default_rng(SEED)
    traits = sample_traits(N, rng_traits)
    trait_summary = {k: dict(median=pct(v, 50), p10=pct(v, 10), p90=pct(v, 90)) for k, v in traits.items()}

    results, raw_for_sens = [], {}
    for i, (name, p) in enumerate(NICHES.items()):
        rng = np.random.default_rng(SEED + 1000 + i)
        r = simulate(name, p, traits, rng)
        m = metrics(name, p, r)
        results.append(m)
        raw_for_sens[name] = r
        print(f"{LABELS[name]:32s} score={m['score']:6.2f}  P(1er cliente<=3m)={m['p_first_client_m3']:.1%}  "
              f"P(3k MRR<=12m)={m['p_mrr_3k_by_m12']:.1%}  MRR24 med={m['mrr_m24_median']:,.0f}€")

    ranking = sorted(results, key=lambda x: -x["score"])
    for rank, m in enumerate(ranking, 1):
        m["rank"] = rank

    # --- Sensibilidad 1: correlación rasgos -> éxito (log ingreso acumulado), por nicho y media ---
    trait_names = list(traits.keys())
    corr_by_niche = {}
    for name in NICHES:
        y = np.log1p(np.maximum(raw_for_sens[name]["cum_revenue"], 0))
        corr_by_niche[name] = {t: round(float(np.corrcoef(traits[t], y)[0, 1]), 3) for t in trait_names}
    corr_mean = {t: round(float(np.mean([corr_by_niche[n][t] for n in NICHES])), 3) for t in trait_names}

    # --- Sensibilidad 2: contrafactuales (¿qué cambiaría el ganador?) ---
    traits_s = {k: v[:N_SENS] for k, v in traits.items()}
    counterfactuals = {}
    for sname, ov in SENSITIVITY.items():
        scores = {}
        for i, (name, p) in enumerate(NICHES.items()):
            rng = np.random.default_rng(SEED + 5000 + i)  # misma semilla entre contrafactuales
            r = simulate(name, p, traits_s, rng, overrides=ov)
            scores[name] = metrics(name, p, r)["score"]
        ordered = sorted(scores.items(), key=lambda kv: -kv[1])
        counterfactuals[sname] = dict(label=SENS_LABELS[sname], winner=ordered[0][0],
                                      winner_label=LABELS[ordered[0][0]], scores={k: round(v, 2) for k, v in ordered})
        print(f"Contrafactual {SENS_LABELS[sname]:45s} ganador: {LABELS[ordered[0][0]]}")

    runtime = round(time.time() - t0, 1)
    payload = dict(
        meta=dict(seed=SEED, scenarios_per_niche=N, niches=len(NICHES), months=MONTHS,
                  sensitivity_scenarios_per_niche=N_SENS, runtime_seconds=runtime,
                  warning="Probabilidades = supuestos de decisión conservadores, no promesas ni datos de mercado."),
        trait_distributions_median_p10_p90=trait_summary,
        niche_parameters=NICHES,
        ranking=ranking,
        sensitivity_correlations=dict(mean_across_niches=corr_mean, by_niche=corr_by_niche),
        counterfactuals=counterfactuals,
    )
    JSON_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    MD_PATH.write_text(build_report(payload), encoding="utf-8")
    print(f"\nGuardado: {JSON_PATH}\nGuardado: {MD_PATH}\nTiempo: {runtime}s")


def eur(x):
    return f"{x:,.0f} €".replace(",", ".")


def pc(x):
    return f"{x:.1%}".replace(".", ",")


def build_report(d):
    r = d["ranking"]
    top5 = r[:5]
    lines = []
    A = lines.append
    A("# Simulación Monte Carlo gigante de nichos — agencia de Nathan (2026-12-28)")
    A("")
    A("> **Aviso:** todas las probabilidades son **supuestos de decisión conservadores**, no promesas "
      "ni datos de mercado medidos. Sirven para comparar nichos bajo las mismas reglas, no para "
      "predecir ingresos. Ningún nicho se ha defendido por inercia (cocinas/ventanas compiten en igualdad).")
    A("")
    A("## Metodología")
    A("")
    A(f"- **{d['meta']['scenarios_per_niche']:,} escenarios por nicho × {d['meta']['niches']} nichos**, "
      f"horizonte {d['meta']['months']} meses, semilla fija `{d['meta']['seed']}` (reproducible).".replace(",", "."))
    A("- **Comparación pareada:** el mismo Nathan simulado (mismas horas, constancia, ventas, técnica, "
      "capital, red y captación online) prueba cada nicho; el ranking no es ruido de muestreo.")
    A("- Cada mes: horas efectivas → carga de entrega/soporte/admin → horas de venta → contactos → "
      "respuestas → reuniones con dueño → cierres (con ciclo de venta) → clientes → churn → ingresos "
      "(setup + mensual) → costes (herramientas, freelance por sobrecarga, incidentes legales/datos).")
    A("- Incluye: aprendizaje comercial con reuniones, prueba social que diluye la penalización por edad, "
      "saturación al acercarse al techo de clientes, agotamiento del pool de prospectos alcanzables, estacionalidad, volatilidad de ingreso en nichos de "
      "proyecto, sobrecarga que sube el churn y **abandono del proyecto** (sin ingresos o burnout).")
    A("- **Puntuación 0-100:** 10% primer cliente ≤3 meses, 15% ≥1.000 € MRR ≤6m, 20% ≥3.000 € MRR ≤12m, "
      "15% ≥5.000 € MRR ≤24m, 15% MRR mediano mes 24 (tope 8.000 €), 10% MRR p75 mes 24 (tope 15.000 €), "
      "5% beneficio acumulado mediano (tope 60.000 €), 5% suelo (beneficio p10 ≥ 0), 5% potencial de empresa grande.")
    A("")
    A("### Nathan simulado (distribuciones, mediana [p10–p90])")
    A("")
    t = d["trait_distributions_median_p10_p90"]
    A(f"- Horas/semana: **{t['hours_week']['median']:.1f}** [{t['hours_week']['p10']:.1f}–{t['hours_week']['p90']:.1f}] "
      f"(antes de aplicar constancia; días liados de grado superior).")
    A(f"- Constancia: {t['consistency']['median']:.2f} [{t['consistency']['p10']:.2f}–{t['consistency']['p90']:.2f}] · "
      f"Ventas inicial: {t['sales']['median']:.2f} · Técnica: {t['tech']['median']:.2f} · "
      f"Captación online: {t['online']['median']:.2f} · Red local: {t['network']['median']:.2f} · "
      f"Capital: {eur(t['capital']['median'])} [{eur(t['capital']['p10'])}–{eur(t['capital']['p90'])}].")
    A("- Online por defecto; presencial ocasional en Madrid norte reduce un 25% la penalización por edad "
      "en nichos locales densos. Sin equipo al inicio; freelance solo como coste por sobrecarga.")
    A("")
    A("### Supuestos por nicho (juicio conservador, no medidos)")
    A("")
    A("| Nicho | Setup | €/mes/cliente | Resp. | Reun. | Cierre | Ciclo (m) | Churn/mes | h/cliente/mes | Compet. | Edad | Online | Densidad | Legal | Techo clientes | Empresa grande |")
    A("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for name, p in d["niche_parameters"].items():
        A(f"| {LABELS[name]} | {eur(p['setup'])} | {eur(p['retainer'])} | {pc(p['reply'])} | {pc(p['meeting'])} | "
          f"{pc(p['close'])} | {p['cycle']:.1f} | {pc(p['churn'])} | {p['delivery']+p['support']:.1f} | {p['competition']:.2f} | "
          f"{p['trust_age']:.2f} | {p['online_fit']:.2f} | {p['density']:.2f} | {p['legal']:.2f} | {p['ceiling']} | {p['large']:.2f} |")
    A("")
    A("En nichos de proyecto (cocinas, ventanas, reformas, baños, clima/solar) el €/mes/cliente es el "
      "equivalente mensual esperado de leads/citas/comisión, con alta volatilidad; en el resto es retainer. "
      "El ticket real de cada escenario varía lognormalmente (σ=0,35) alrededor del mediano.")
    A("")
    A("## Ranking completo (24 meses)")
    A("")
    A("| # | Nicho | Score | 1er cliente ≤3m | ≥1k MRR ≤6m | ≥3k MRR ≤12m | ≥5k MRR ≤24m | ≥10k MRR ≤24m | MRR m24 med. | MRR m24 p90 | Benef. acum. med. | Sin cliente 24m | Abandono |")
    A("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for m in r:
        A(f"| {m['rank']} | {m['label']} | **{m['score']:.1f}** | {pc(m['p_first_client_m3'])} | {pc(m['p_mrr_1k_by_m6'])} | "
          f"{pc(m['p_mrr_3k_by_m12'])} | {pc(m['p_mrr_5k_by_m24'])} | {pc(m['p_mrr_10k_by_m24'])} | {eur(m['mrr_m24_median'])} | "
          f"{eur(m['mrr_m24_p90'])} | {eur(m['cum_profit_24m_median'])} | {pc(m['p_never_client_24m'])} | {pc(m['p_quit_24m'])} |")
    A("")
    A("## Top 5 en detalle")
    A("")
    for m in top5:
        A(f"### {m['rank']}. {m['label']} — score {m['score']:.1f}")
        A(f"- Primer cliente: {pc(m['p_first_client_m3'])} en ≤3 meses, {pc(m['p_first_client_m6'])} en ≤6; "
          f"mediana mes {m['median_first_client_month']:.0f}; sin ningún cliente en 24m: {pc(m['p_never_client_24m'])}.")
        A(f"- MRR: ≥1.000 € antes del mes 6 en {pc(m['p_mrr_1k_by_m6'])} de escenarios; ≥3.000 € antes del 12 en "
          f"{pc(m['p_mrr_3k_by_m12'])}; ≥5.000 € antes del 24 en {pc(m['p_mrr_5k_by_m24'])}; ≥10.000 € en {pc(m['p_mrr_10k_by_m24'])}.")
        A(f"- MRR mes 12: p10 {eur(m['mrr_m12_p10'])} · mediana {eur(m['mrr_m12_median'])} · p90 {eur(m['mrr_m12_p90'])}. "
          f"Mes 24: p10 {eur(m['mrr_m24_p10'])} · mediana {eur(m['mrr_m24_median'])} · p75 {eur(m['mrr_m24_p75'])} · p90 {eur(m['mrr_m24_p90'])}.")
        A(f"- Clientes mes 24: mediana {m['clients_m24_median']:.0f}, p90 {m['clients_m24_p90']:.0f}. "
          f"Beneficio acumulado 24m: p10 {eur(m['cum_profit_24m_p10'])} · mediana {eur(m['cum_profit_24m_median'])} · p90 {eur(m['cum_profit_24m_p90'])}. "
          f"Abandono del proyecto: {pc(m['p_quit_24m'])}.")
        A("")
    A("## Sensibilidad: qué mueve el resultado")
    A("")
    A("Correlación media entre cada rasgo de Nathan y el log del ingreso acumulado a 24 meses "
      "(media de los 12 nichos; 0 = nada, 1 = todo):")
    A("")
    names_es = dict(hours_week="Horas semanales", consistency="Constancia", sales="Aptitud de ventas",
                    tech="Técnica", capital="Capital inicial", network="Red local", online="Captación online")
    for trait, corr in sorted(d["sensitivity_correlations"]["mean_across_niches"].items(), key=lambda kv: -abs(kv[1])):
        A(f"- **{names_es[trait]}: {corr:.2f}**")
    A("")
    A(f"Contrafactuales ({d['meta']['sensitivity_scenarios_per_niche']:,} escenarios/nicho, mismas semillas): "
      "quién ganaría si cambiara una palanca.".replace(",", "."))
    A("")
    A("| Escenario | Ganador | Score ganador | 2º | Score 2º | Score del ganador base |")
    A("|---|---|---:|---|---:|---:|")
    base_winner = d["counterfactuals"]["base"]["winner"]
    for key, cf in d["counterfactuals"].items():
        items = list(cf["scores"].items())
        A(f"| {cf['label']} | **{cf['winner_label']}** | {items[0][1]:.1f} | {LABELS[items[1][0]]} | {items[1][1]:.1f} | "
          f"{cf['scores'][base_winner]:.1f} |")
    A("")
    A("## Qué cambiaría el ganador")
    A("")
    changed = [(cf["label"], cf["winner_label"]) for k, cf in d["counterfactuals"].items()
               if k != "base" and cf["winner"] != base_winner]
    if changed:
        for label, winner in changed:
            A(f"- Con **{label.lower()}**, el ganador pasaría a ser **{winner}**.")
    else:
        A(f"- Ninguna palanca individual probada cambia el ganador (**{LABELS[base_winner]}**): "
          "la ventaja es robusta a horas, ventas, constancia, confianza/edad, online, capital, red, técnica y ticket ×1,4 por separado.")
    A("- El ganador también cambiaría si los supuestos base fueran otros: p. ej. un ticket real mucho mayor "
      "en un nicho de proyecto (comisión por cocina vendida en vez de retainer de leads), un churn mucho menor "
      "por un servicio pegajoso, o acceso privilegiado a dueños (red familiar/sectorial) en un nicho concreto. "
      "Eso no lo sabe la simulación: lo decide la validación real con dueños.")
    A("- Ojo con la lectura: el score premia facturar pronto y con suelo decente. Si el criterio dominante "
      "fuera solo techo a 5-10 años (empresa grande), ecommerce/SaaS B2B y clínicas subirían; si fuera solo "
      "primer euro, subirían los nichos locales de acceso fácil al dueño.")
    A("")
    A("## Limitaciones")
    A("")
    A("- Parámetros de embudo/ticket/churn son supuestos declarados, no mediciones; cambiarlos cambia el ranking. "
      "La tabla de supuestos permite discutirlos uno a uno.")
    A("- No modela: calidad concreta de la oferta, diferenciación, referidos/word-of-mouth compuesto, "
      "contratación de equipo más allá de freelance por sobrecarga, impuestos/autónomo, ni ciclos económicos.")
    A("- El abandono y la constancia son la mayor fuente de escenarios malos en todos los nichos: "
      "el nicho importa menos que sostener la captación 6 meses.")
    A("")
    A(f"_Reproducible: `python3 simulacion_gigante_nichos_20261228.py` (semilla {d['meta']['seed']}, "
      f"~{d['meta']['runtime_seconds']:.0f}s). Datos completos en `resultados_gigante_nichos_20261228.json`._")
    text = "\n".join(lines) + "\n"
    text = text.replace("nichos**. horizonte", "nichos**, horizonte")
    text = text.replace("escenarios/nicho. mismas", "escenarios/nicho, mismas")
    # decimales con coma (sin tocar separadores de miles tipo 2.048)
    text = re.sub(r"(\d)\.(\d{1,2})(?!\d)", r"\1,\2", text)
    return text


if __name__ == "__main__":
    main()
