# Simulación Monte Carlo gigante de nichos — agencia de Nathan (2026-12-28)

> **Aviso:** todas las probabilidades son **supuestos de decisión conservadores**, no promesas ni datos de mercado medidos. Sirven para comparar nichos bajo las mismas reglas, no para predecir ingresos. Ningún nicho se ha defendido por inercia (cocinas/ventanas compiten en igualdad).

## Metodología

- **100.000 escenarios por nicho × 12 nichos**, horizonte 24 meses. semilla fija `20261228` (reproducible).
- **Comparación pareada:** el mismo Nathan simulado (mismas horas, constancia, ventas, técnica, capital, red y captación online) prueba cada nicho; el ranking no es ruido de muestreo.
- Cada mes: horas efectivas → carga de entrega/soporte/admin → horas de venta → contactos → respuestas → reuniones con dueño → cierres (con ciclo de venta) → clientes → churn → ingresos (setup + mensual) → costes (herramientas, freelance por sobrecarga, incidentes legales/datos).
- Incluye: aprendizaje comercial con reuniones, prueba social que diluye la penalización por edad, saturación al acercarse al techo de clientes, agotamiento del pool de prospectos alcanzables, estacionalidad, volatilidad de ingreso en nichos de proyecto, sobrecarga que sube el churn y **abandono del proyecto** (sin ingresos o burnout).
- **Puntuación 0-100:** 10% primer cliente ≤3 meses, 15% ≥1.000 € MRR ≤6m, 20% ≥3.000 € MRR ≤12m, 15% ≥5.000 € MRR ≤24m, 15% MRR mediano mes 24 (tope 8.000 €), 10% MRR p75 mes 24 (tope 15.000 €), 5% beneficio acumulado mediano (tope 60.000 €), 5% suelo (beneficio p10 ≥ 0), 5% potencial de empresa grande.

### Nathan simulado (distribuciones, mediana [p10–p90])

- Horas/semana: **12,0** [7,0–20,6] (antes de aplicar constancia; días liados de grado superior).
- Constancia: 0,68 [0,44–0,87] · Ventas inicial: 0,50 · Técnica: 0,58 · Captación online: 0,58 · Red local: 0,26 · Capital: 499 € [179 €–1.385 €].
- Online por defecto; presencial ocasional en Madrid norte reduce un 25% la penalización por edad en nichos locales densos. Sin equipo al inicio; freelance solo como coste por sobrecarga.

### Supuestos por nicho (juicio conservador, no medidos)

| Nicho | Setup | €/mes/cliente | Resp. | Reun. | Cierre | Ciclo (m) | Churn/mes | h/cliente/mes | Compet. | Edad | Online | Densidad | Legal | Techo clientes | Empresa grande |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Cocinas | 600 € | 900 € | 6,2% | 35,0% | 12,0% | 1,5 | 9,0% | 8,0 | 0,65 | 0,45 | 0,55 | 0,55 | 0,15 | 18 | 0,45 |
| Ventanas | 500 € | 700 € | 6,2% | 38,0% | 13,0% | 1,2 | 10,0% | 6,5 | 0,60 | 0,40 | 0,55 | 0,60 | 0,15 | 20 | 0,40 |
| Reformas integrales | 500 € | 800 € | 5,5% | 40,0% | 11,0% | 1,0 | 12,0% | 10,0 | 0,75 | 0,50 | 0,50 | 0,85 | 0,25 | 22 | 0,50 |
| Baños | 500 € | 750 € | 5,5% | 38,0% | 12,0% | 1,1 | 11,0% | 8,5 | 0,70 | 0,45 | 0,50 | 0,70 | 0,20 | 20 | 0,42 |
| Clima / solar / instalaciones | 800 € | 1.100 € | 4,7% | 32,0% | 10,0% | 1,8 | 9,0% | 9,0 | 0,85 | 0,55 | 0,60 | 0,65 | 0,45 | 18 | 0,60 |
| Clínicas dentales | 900 € | 1.200 € | 5,5% | 30,0% | 11,0% | 1,4 | 6,0% | 7,5 | 0,80 | 0,50 | 0,75 | 0,90 | 0,50 | 30 | 0,75 |
| Clínicas estéticas | 900 € | 1.300 € | 6,2% | 32,0% | 11,0% | 1,2 | 9,0% | 8,0 | 0,90 | 0,45 | 0,85 | 0,85 | 0,60 | 30 | 0,70 |
| Inmobiliarias | 500 € | 650 € | 6,2% | 42,0% | 13,0% | 0,8 | 11,0% | 7,0 | 0,75 | 0,35 | 0,70 | 0,90 | 0,30 | 35 | 0,65 |
| Academias / formación | 500 € | 550 € | 7,0% | 40,0% | 13,0% | 0,9 | 10,5% | 6,5 | 0,70 | 0,30 | 0,80 | 0,80 | 0,25 | 35 | 0,65 |
| Talleres | 350 € | 400 € | 5,5% | 45,0% | 14,0% | 0,6 | 8,0% | 6,0 | 0,45 | 0,35 | 0,40 | 0,85 | 0,15 | 40 | 0,45 |
| Abogados / gestorías | 1.000 € | 1.100 € | 3,9% | 25,0% | 8,0% | 2,2 | 4,5% | 7,5 | 0,65 | 0,75 | 0,55 | 0,75 | 0,80 | 25 | 0,70 |
| Ecommerce / SaaS B2B | 1.200 € | 1.400 € | 3,9% | 30,0% | 9,0% | 1,6 | 7,0% | 10,5 | 0,90 | 0,40 | 1,00 | 0,10 | 0,35 | 40 | 1,00 |

En nichos de proyecto (cocinas, ventanas, reformas, baños, clima/solar) el €/mes/cliente es el equivalente mensual esperado de leads/citas/comisión, con alta volatilidad; en el resto es retainer. El ticket real de cada escenario varía lognormalmente (σ=0,35) alrededor del mediano.

## Ranking completo (24 meses)

| # | Nicho | Score | 1er cliente ≤3m | ≥1k MRR ≤6m | ≥3k MRR ≤12m | ≥5k MRR ≤24m | ≥10k MRR ≤24m | MRR m24 med. | MRR m24 p90 | Benef. acum. med. | Sin cliente 24m | Abandono |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Academias / formación | **11,2** | 15,4% | 20,3% | 8,0% | 3,0% | 0,1% | 383 € | 2.048 € | 8.506 € | 12,6% | 37,4% |
| 2 | Inmobiliarias | **10,9** | 17,6% | 21,5% | 8,3% | 3,4% | 0,2% | 0 € | 2.128 € | 7.579 € | 15,5% | 38,8% |
| 3 | Clínicas estéticas | **10,2** | 6,0% | 23,0% | 9,2% | 5,8% | 0,5% | 0 € | 2.210 € | 3.129 € | 37,6% | 51,2% |
| 4 | Ecommerce / SaaS B2B | **9,8** | 2,9% | 16,8% | 6,9% | 5,0% | 0,5% | 0 € | 2.260 € | 1.454 € | 45,2% | 55,7% |
| 5 | Clínicas dentales | **8,4** | 4,3% | 16,9% | 5,9% | 4,1% | 0,3% | 0 € | 2.236 € | 1.554 € | 43,8% | 54,7% |
| 6 | Talleres | **6,1** | 17,9% | 7,6% | 1,4% | 0,5% | 0,0% | 272 € | 1.498 € | 4.252 € | 19,6% | 41,2% |
| 7 | Reformas integrales | **5,5** | 8,1% | 12,4% | 2,8% | 1,0% | 0,0% | 0 € | 1.239 € | 1.394 € | 34,3% | 49,5% |
| 8 | Ventanas | **4,3** | 6,8% | 9,2% | 2,2% | 0,7% | 0,0% | 0 € | 1.209 € | 1.671 € | 34,5% | 49,3% |
| 9 | Baños | **3,8** | 6,8% | 9,1% | 1,8% | 0,5% | 0,0% | 0 € | 1.074 € | 633 € | 38,7% | 51,6% |
| 10 | Clima / solar / instalaciones | **3,7** | 1,0% | 7,6% | 1,5% | 0,5% | 0,0% | 0 € | 946 € | -1.872 € | 61,1% | 62,7% |
| 11 | Cocinas | **3,5** | 3,4% | 8,9% | 1,6% | 0,5% | 0,0% | 0 € | 1.087 € | -788 € | 49,3% | 57,1% |
| 12 | Abogados / gestorías | **2,8** | 0,3% | 3,3% | 0,3% | 0,1% | 0,0% | 0 € | 774 € | -2.208 € | 78,1% | 70,0% |

## Top 5 en detalle

### 1. Academias / formación — score 11,2
- Primer cliente: 15,4% en ≤3 meses, 59,1% en ≤6; mediana mes 6; sin ningún cliente en 24m: 12,6%.
- MRR: ≥1.000 € antes del mes 6 en 20,3% de escenarios; ≥3.000 € antes del 12 en 8,0%; ≥5.000 € antes del 24 en 3,0%; ≥10.000 € en 0,1%.
- MRR mes 12: p10 0 € · mediana 519 € · p90 2.020 €. Mes 24: p10 0 € · mediana 383 € · p75 1.087 € · p90 2.048 €.
- Clientes mes 24: mediana 1, p90 3. Beneficio acumulado 24m: p10 -1.680 € · mediana 8.506 € · p90 31.661 €. Abandono del proyecto: 37,4%.

### 2. Inmobiliarias — score 10,9
- Primer cliente: 17,6% en ≤3 meses, 54,7% en ≤6; mediana mes 6; sin ningún cliente en 24m: 15,5%.
- MRR: ≥1.000 € antes del mes 6 en 21,5% de escenarios; ≥3.000 € antes del 12 en 8,3%; ≥5.000 € antes del 24 en 3,4%; ≥10.000 € en 0,2%.
- MRR mes 12: p10 0 € · mediana 508 € · p90 2.070 €. Mes 24: p10 0 € · mediana 0 € · p75 1.086 € · p90 2.128 €.
- Clientes mes 24: mediana 0, p90 3. Beneficio acumulado 24m: p10 -1.728 € · mediana 7.579 € · p90 30.710 €. Abandono del proyecto: 38,8%.

### 3. Clínicas estéticas — score 10,2
- Primer cliente: 6,0% en ≤3 meses, 28,3% en ≤6; mediana mes 11; sin ningún cliente en 24m: 37,6%.
- MRR: ≥1.000 € antes del mes 6 en 23,0% de escenarios; ≥3.000 € antes del 12 en 9,2%; ≥5.000 € antes del 24 en 5,8%; ≥10.000 € en 0,5%.
- MRR mes 12: p10 0 € · mediana 0 € · p90 2.154 €. Mes 24: p10 0 € · mediana 0 € · p75 1.007 € · p90 2.210 €.
- Clientes mes 24: mediana 0, p90 1. Beneficio acumulado 24m: p10 -2.016 € · mediana 3.129 € · p90 31.443 €. Abandono del proyecto: 51,2%.

### 4. Ecommerce / SaaS B2B — score 9,8
- Primer cliente: 2,9% en ≤3 meses, 19,7% en ≤6; mediana mes 18; sin ningún cliente en 24m: 45,2%.
- MRR: ≥1.000 € antes del mes 6 en 16,8% de escenarios; ≥3.000 € antes del 12 en 6,9%; ≥5.000 € antes del 24 en 5,0%; ≥10.000 € en 0,5%.
- MRR mes 12: p10 0 € · mediana 0 € · p90 2.042 €. Mes 24: p10 0 € · mediana 0 € · p75 1.009 € · p90 2.260 €.
- Clientes mes 24: mediana 0, p90 1. Beneficio acumulado 24m: p10 -1.776 € · mediana 1.454 € · p90 29.712 €. Abandono del proyecto: 55,7%.

### 5. Clínicas dentales — score 8,4
- Primer cliente: 4,3% en ≤3 meses, 22,6% en ≤6; mediana mes 16; sin ningún cliente en 24m: 43,8%.
- MRR: ≥1.000 € antes del mes 6 en 16,9% de escenarios; ≥3.000 € antes del 12 en 5,9%; ≥5.000 € antes del 24 en 4,1%; ≥10.000 € en 0,3%.
- MRR mes 12: p10 0 € · mediana 0 € · p90 1.932 €. Mes 24: p10 0 € · mediana 0 € · p75 1.065 € · p90 2.236 €.
- Clientes mes 24: mediana 0, p90 2. Beneficio acumulado 24m: p10 -1.920 € · mediana 1.554 € · p90 29.206 €. Abandono del proyecto: 54,7%.

## Sensibilidad: qué mueve el resultado

Correlación media entre cada rasgo de Nathan y el log del ingreso acumulado a 24 meses (media de los 12 nichos; 0 = nada, 1 = todo):

- **Horas semanales: 0,32**
- **Captación online: 0,14**
- **Constancia: 0,13**
- **Aptitud de ventas: 0,09**
- **Capital inicial: 0,08**
- **Red local: 0,07**
- **Técnica: 0,04**

Contrafactuales (30.000 escenarios/nicho, mismas semillas): quién ganaría si cambiara una palanca.

| Escenario | Ganador | Score ganador | 2º | Score 2º | Score del ganador base |
|---|---|---:|---|---:|---:|
| Base | **Academias / formación** | 11,2 | Inmobiliarias | 10,9 | 11,2 |
| Horas semanales ×1,6 | **Inmobiliarias** | 21,9 | Academias / formación | 21,6 | 21,6 |
| Ventas fuertes (+0,25) | **Inmobiliarias** | 13,7 | Academias / formación | 13,6 | 13,6 |
| Constancia alta (+0,25) | **Academias / formación** | 15,1 | Inmobiliarias | 15,0 | 15,1 |
| Confianza/edad resuelta (penalización ×0,35) | **Academias / formación** | 12,2 | Inmobiliarias | 11,8 | 12,2 |
| Captación online excelente | **Academias / formación** | 19,6 | Inmobiliarias | 19,2 | 19,6 |
| Capital inicial 3.000 € | **Inmobiliarias** | 18,4 | Academias / formación | 18,3 | 18,3 |
| Red local fuerte (+0,40) | **Inmobiliarias** | 15,3 | Academias / formación | 14,8 | 14,8 |
| Técnica fuerte (+0,30) | **Inmobiliarias** | 12,8 | Academias / formación | 12,8 | 12,8 |
| Ticket ×1,4 (posicionamiento premium) | **Academias / formación** | 16,4 | Inmobiliarias | 15,9 | 16,4 |

## Qué cambiaría el ganador

- Con **horas semanales ×1,6**, el ganador pasaría a ser **Inmobiliarias**.
- Con **ventas fuertes (+0,25)**, el ganador pasaría a ser **Inmobiliarias**.
- Con **capital inicial 3.000 €**, el ganador pasaría a ser **Inmobiliarias**.
- Con **red local fuerte (+0,40)**, el ganador pasaría a ser **Inmobiliarias**.
- Con **técnica fuerte (+0,30)**, el ganador pasaría a ser **Inmobiliarias**.
- El ganador también cambiaría si los supuestos base fueran otros: p. ej. un ticket real mucho mayor en un nicho de proyecto (comisión por cocina vendida en vez de retainer de leads), un churn mucho menor por un servicio pegajoso, o acceso privilegiado a dueños (red familiar/sectorial) en un nicho concreto. Eso no lo sabe la simulación: lo decide la validación real con dueños.
- Ojo con la lectura: el score premia facturar pronto y con suelo decente. Si el criterio dominante fuera solo techo a 5-10 años (empresa grande), ecommerce/SaaS B2B y clínicas subirían; si fuera solo primer euro, subirían los nichos locales de acceso fácil al dueño.

## Limitaciones

- Parámetros de embudo/ticket/churn son supuestos declarados, no mediciones; cambiarlos cambia el ranking. La tabla de supuestos permite discutirlos uno a uno.
- No modela: calidad concreta de la oferta, diferenciación, referidos/word-of-mouth compuesto, contratación de equipo más allá de freelance por sobrecarga, impuestos/autónomo, ni ciclos económicos.
- El abandono y la constancia son la mayor fuente de escenarios malos en todos los nichos: el nicho importa menos que sostener la captación 6 meses.

_Reproducible: `python3 simulacion_gigante_nichos_20261228.py` (semilla 20261228, ~69s). Datos completos en `resultados_gigante_nichos_20261228.json`._
