# Análisis gigante — nicho, territorio y decisión VISTO

**Fecha:** 28-12-2026 · **Estado:** decisión provisional de preparación, sin pagos, sin contactos, sin cuentas, sin GitHub.
**Ganador provisional:** ventanas/cerramientos de sustitución en la Comunidad de Madrid como playa de desembarco enero–agosto 2027; Alcobendas / Madrid norte como escaparate cercano; expansión posterior a cerramientos y hogar de ticket alto en España.
**Nombre:** VISTO. **Promesa:** «Ningún presupuesto sin próximo paso».

> Etiquetas: **[DATO]** consta en fuente citada · **[ESTIMACIÓN]** cifra orientativa de tercero · **[INFERENCIA]** deducción propia · **[SUPUESTO]** probabilidad de simulación, no promesa · **[NO VERIFICADO]** no confirmado públicamente. Ningún conteo de este documento se ha inventado: donde no hay conteo verificado, se dice.

---

## 1. Veredicto en una página

La simulación general **no** corona a ventanas: las deja 8/12 con score 4,3. Si la decisión fuera «mejor nicho eterno en abstracto», ganarían academias (11,2) o inmobiliarias (10,9). Ventanas gana **ahora y aquí** por tres hechos fechados que la simulación no modeló:

1. **[DATO]** Existe una convocatoria oficial real —Plan Renove de Ventanas 2026, BOCM 09/12/2026— con solicitudes del 13/01/2027 al 31/08/2027, por orden de llegada y con fondos limitados. Eso crea urgencia con fecha, algo que ningún otro nicho analizado tiene en enero de 2027.
2. **[DATO]** Existe una lista pública oficial de instaladoras adheridas (FENERCOM): un universo de prospectos ya cualificado por un trámite voluntario, sin comprar bases de datos.
3. **[DATO]** El ticket medio documentado de la edición anterior es 7.410 €/vivienda: una sola obra rescatada cubre varias veces, en facturación, el precio de entrada de VISTO (290 €).

La playa es Madrid ene–ago 2027. El producto que sobrevive al plan no es «tramitar subvenciones»: es el sistema de seguimiento de presupuestos (medición → presupuesto → D+2/D+7/D+14 → decisión → fabricación/instalación → reseña/reactivación). Si el plan se agota o el dolor no se valida hablando con instaladores, se pivota con criterios escritos en §9, no por corazonada.

**Cocinas queda descartada como arranque:** 11/12 en simulación (score 3,5), sin ayuda con fecha ni lista oficial equivalente, ciclo largo y decisión emocional. Ticket alto no basta sin ventana temporal.

---

## 2. Simulación gigante: ranking completo

**Método [SUPUESTO]:** 100.000 escenarios por nicho × 12 nichos, horizonte 24 meses, semilla fija 20261228, comparación pareada (el mismo Nathan simulado prueba cada nicho: mediana 12 h/semana antes de constancia, constancia 0,68, ventas 0,50, técnica 0,58, captación online 0,58, red local 0,26, capital ~499 €). Score 0-100 ponderando primer cliente, hitos de MRR, mediana/p75 a 24 meses, beneficio acumulado, suelo y potencial de empresa grande. Detalle y reproducibilidad: `99-datos/simulacion_gigante_nichos_20261228.md`, `99-datos/resultados_gigante_nichos_20261228.json`, script `99-datos/simulacion_gigante_nichos_20261228.py`.

**Aviso obligatorio:** todas las probabilidades son supuestos de decisión conservadores, no datos de mercado ni promesas de ingreso. Sirven para comparar nichos bajo las mismas reglas.

### 2.1 Ranking completo (24 meses)

| # | Nicho | Score | 1er cliente ≤3m | ≥1k MRR ≤6m | ≥3k MRR ≤12m | ≥5k MRR ≤24m | MRR m24 med. | MRR m24 p90 | Benef. acum. med. | Sin cliente 24m | Abandono |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Academias / formación | **11,2** | 15,4% | 20,3% | 8,0% | 3,0% | 383 € | 2.048 € | 8.506 € | 12,6% | 37,4% |
| 2 | Inmobiliarias | **10,9** | 17,6% | 21,5% | 8,3% | 3,4% | 0 € | 2.128 € | 7.579 € | 15,5% | 38,8% |
| 3 | Clínicas estéticas | **10,2** | 6,0% | 23,0% | 9,2% | 5,8% | 0 € | 2.210 € | 3.129 € | 37,6% | 51,2% |
| 4 | Ecommerce / SaaS B2B | **9,8** | 2,9% | 16,8% | 6,9% | 5,0% | 0 € | 2.260 € | 1.454 € | 45,2% | 55,7% |
| 5 | Clínicas dentales | **8,4** | 4,3% | 16,9% | 5,9% | 4,1% | 0 € | 2.236 € | 1.554 € | 43,8% | 54,7% |
| 6 | Talleres | 6,1 | 17,9% | 7,6% | 1,4% | 0,5% | 272 € | 1.498 € | 4.252 € | 19,6% | 41,2% |
| 7 | Reformas integrales | 5,5 | 8,1% | 12,4% | 2,8% | 1,0% | 0 € | 1.239 € | 1.394 € | 34,3% | 49,5% |
| 8 | **Ventanas** | **4,3** | 6,8% | 9,2% | 2,2% | 0,7% | 0 € | 1.209 € | 1.671 € | 34,5% | 49,3% |
| 9 | Baños | 3,8 | 6,8% | 9,1% | 1,8% | 0,5% | 0 € | 1.074 € | 633 € | 38,7% | 51,6% |
| 10 | Clima / solar / instalaciones | 3,7 | 1,0% | 7,6% | 1,5% | 0,5% | 0 € | 946 € | -1.872 € | 61,1% | 62,7% |
| 11 | Cocinas | 3,5 | 3,4% | 8,9% | 1,6% | 0,5% | 0 € | 1.087 € | -788 € | 49,3% | 57,1% |
| 12 | Abogados / gestorías | 2,8 | 0,3% | 3,3% | 0,3% | 0,1% | 0 € | 774 € | -2.208 € | 78,1% | 70,0% |

### 2.2 Top 5 en detalle (supuestos, no promesas)

- **1. Academias 11,2.** Primer cliente ≤3m 15,4%, ≤6m 59,1%, mediana mes 6. Gana por acceso fácil al dueño y ciclo corto. **[INFERENCIA]** Pero techo y ticket bajos y estacionalidad septiembre/enero: es el mejor nicho para facturar pronto algo pequeño, no necesariamente para construir la empresa grande que Nathan quiere en 2027.
- **2. Inmobiliarias 10,9.** Primer cliente ≤3m 17,6% (el mejor), ≥1k MRR ≤6m 21,5%. **Rival real de VISTO** y primer destino de pivote. Contra: CRM inmobiliarios ya implantados (Inmovilla/Witei como estándar sectorial), dependencia de portales (Idealista/Fotocasa) y competencia de agencias especializadas. El valor estaría en velocidad de respuesta y post-visita, no en captación.
- **3. Clínicas estéticas 10,2.** Mejor ≥1k/≥3k/≥5k del ranking, pero primer cliente lento (6,0% ≤3m, mediana mes 11) y abandono 51,2%. Contra: datos de salud, confianza, marca personal del médico, regulación publicitaria sanitaria.
- **4. Ecommerce/SaaS B2B 9,8.** Mejor techo a largo plazo (empresa grande 1,00 en supuestos), peor arranque: primer cliente ≤3m 2,9%, mediana mes 18, sin cliente 24m 45,2%. Sin urgencia fechada ni lista cualificada, y contra CRM baratos. Es destino de expansión con casos, no playa de desembarco.
- **5. Clínicas dentales 8,4.** Recurrente pegajoso (churn supuesto 6%/mes) pero arranque lento y software vertical ya instalado (Dentalink y similares, 39–99 €/mes según comparativas). Mismo riesgo de datos de salud que estética, algo menor en lo comercial si no se toca historia clínica.

### 2.3 El resto, y dónde quedan ventanas y cocinas

Talleres (6,1) factura pronto pero con techo bajo. Reformas integrales (5,5) y baños (3,8) sufren volatilidad de proyecto y mano de obra como cuello de botella. **Ventanas (4,3, 8/12)** queda penalizada en la simulación por churn supuesto alto (10%/mes), ticket de servicio moderado (700 €/mes equivalente) y competencia 0,60. Clima/solar (3,7) paga ciclo largo y actores grandes. **Cocinas (3,5, 11/12)**: primer cliente ≤3m 3,4%, sin cliente 24m 49,3%, beneficio mediano negativo. Abogados/gestorías (2,8) cierra por confianza, ciclo 2,2 meses y riesgo legal/datos.

### 2.4 Qué NO modeló la simulación (y por qué cambia la decisión)

La simulación compara nichos «en régimen», sin shocks. No modeló:

1. **El shock Plan Renove:** una convocatoria oficial con fecha de apertura (13/01/2027), fondos limitados (3.244.565,07 €) y orden de llegada. Eso comprime el ciclo de venta del instalador y da a VISTO un motivo de contacto fechado («antes de que se agoten los fondos, que tus presupuestos no se queden abiertos»).
2. **La lista FENERCOM:** un universo de prospectos cualificado y público. La simulación supone captación genérica; aquí el pool inicial viene segmentado por la propia administración.
3. **La carga administrativa fechada del instalador adherido:** expediente, doble firma, subsanación en 10 días hábiles, documentación en ~40 días o se libera el incentivo. Dolor concreto con plazo, no «marketing» abstracto.
4. **La oferta escalera concreta de VISTO** (290 € poner al día hasta 40 presupuestos → 900 € sistema → 99/290 €/mes): la simulación usó setup 500 € y 700 €/mes equivalente para ventanas, no esta escalera de entrada pequeña y medible.

**[INFERENCIA]** Con shock + lista + escalera, la probabilidad de primeras conversaciones cualificadas en ventanas-Madrid en enero es estructuralmente distinta a la del nicho «ventanas en abstracto». Eso no convierte el 4,3 en un 11: convierte enero–agosto 2027 en una ventana de validación barata y con fecha de caducidad clara. Si la validación falla, los scores dicen adónde pivotar (§9).

### 2.5 Sensibilidad de la simulación

Correlación con el ingreso acumulado a 24 meses: **horas semanales 0,32**, captación online 0,14, constancia 0,13, ventas 0,09, capital 0,08, red local 0,07, técnica 0,04. Contrafactuales: con horas ×1,6, ventas fuertes, capital 3.000 €, red local fuerte o técnica fuerte, el ganador pasaría a **inmobiliarias**. Lectura: el nicho importa menos que sostener horas y captación seis meses; y el rival a vigilar es inmobiliarias, no cocinas.

---

## 3. Territorio: Alcobendas, Sanse y Madrid norte

Informe completo: `02-investigacion-negocios/2026-12-28-investigacion-local-alcobendas-madrid-norte.md`.

- **[DATO]** Alcobendas: 123.342 habitantes (INE, 1-01-2025), renta neta media por persona 23.325 € en 2024 (46% más que España), 10.393 empresas con sede (DIRCE). San Sebastián de los Reyes: 96.992 habitantes. Unidad urbana continua: mercado local ~220.000 habitantes.
- **[DATO]** Alcobendas combina casco/ensanche de piso familiar con segmento prime (La Moraleja, El Soto, Encinar) de tickets de reforma/ventanas muy superiores a la media. El prime está defendido por recomendación; la entrada natural es ensanche/casco/Sanse/Tres Cantos.
- **[DATO]** Tejido local de ventanas: independientes y distribuidores de marcas (Kömmerling, Rehau, K-Line, Cortizo…) con tienda/taller en Alcobendas/Sanse. Ejemplos públicos en el informe local.
- **[INFERENCIA]** Ventaja local de ventanas: **alta** (2ª en el ranking local, tras reformas/cocinas/baños; el clúster «hogar ticket alto» —reformas, ventanas, clima— es el de mayor ventaja). El presencial ocasional en 15–30 minutos es arma de credibilidad, no base del modelo: online-first, presencial como plus si el dueño lo pide.
- **[INFERENCIA]** Alcobendas sola no da volumen (en Sanse figuran 5 instaladoras adheridas según medio local, §5). El escaparate útil es **Comunidad de Madrid entera**, con Alcobendas/Sanse como prueba de cercanía.

Ranking de ventaja local (informe local): 1 reformas/cocinas/baños, **2 ventanas/cerramientos**, 3 clima/solar, 4 dentales, 5 estética, 6 inmobiliarias, 7 academias, 8 talleres, 9 abogados/gestorías, 10 ecommerce/SaaS (nula al arrancar).

---

## 4. Demanda pública online

Informe completo: `02-investigacion-negocios/2026-12-28-demanda-publica-online-nichos.md`. Sin login ni censo de plataformas: **no hay conteos comparables de encargos por nicho** y cualquier ranking por volumen sería inventado.

Ranking por encaje (estimación propia del informe, 1-5): 1 reformas baños/cocinas 4,6 · 2 clínicas dentales/estéticas 4,4 · 3 inmobiliarias 4,2 · 4 clima/solar 4,0 · 5 academias 3,7 · **6 ventanas/cerramientos 3,6** (subnicho premium dentro de hogar ticket alto) · 7 talleres 3,4 · 8 abogados/gestorías 3,3 · 9 ecommerce 3,1 · 10 SaaS B2B 3,0 para Nathan hoy.

Lecturas que mandan:

- **[DATO]** Solo el 7,6% de microempresas españolas (<10 empleados) usaba CRM en 2025 (Eurostat/INE vía tercero). Hueco enorme, madurez baja: la oferta debe ser «te lo dejo funcionando», no «compra un CRM».
- **[INFERENCIA]** Ya hay software y agencias vendiendo el sistema en cada nicho: eso valida el dolor y a la vez prohíbe vender «otro CRM». VISTO vende **implantación y seguimiento hecho**, sobre herramientas gratuitas o del cliente.
- **[DATO]** Suelo público de precio en España para un flujo simple de automatización: ~190 € + IVA (freelance publicado). Por debajo, se compite contra freelancers baratos y software de 29–129 €/mes.

---

## 5. Verificación Plan Renove / FENERCOM (con URLs)

Informe completo: `02-investigacion-negocios/2026-12-28-verificacion-ventanas-plan-renove-fenercom.md`.

### 5.1 La convocatoria existe y es oficial

- **[DATO]** Nombre oficial: **Plan Renove de Ventanas 2026** (no 2027: la ejecución y las solicitudes caen en 2027). Convocatoria publicada el 09/12/2026, BOCM nº 295 (BOCM-20261209-17), Orden 3607/2026. Organismo gestor: Fundación de la Energía de la Comunidad de Madrid (FENERCOM).
  - Ficha oficial: https://www.fenercom.com/actuacion/plan-renove-de-ventanas-2026/
  - Extracto BOCM (PDF): https://bocm.es/boletin/CM_Orden_BOCM/2026/12/09/BOCM-20261209-17.PDF
  - Ficha BOCM: https://www.bocm.es/node/969420
- **[DATO]** Presupuesto total vigente: **3.244.565,07 €**.
- **[DATO]** Actuaciones subvencionables (factura y pago): 09/12/2026–31/08/2027. Presentación de solicitudes: **13/01/2027–31/08/2027**, por orden de registro hasta agotar crédito.
- **[DATO]** Cuantía: **120 €/m² de vidrio instalado**, +40 € por motor de persiana subvencionable, 180 €/m² en zonas de incendio Sierra Oeste listadas. **Máximo 3.000 € por beneficiario**, una subvención por vivienda.
- **[DATO]** Beneficiarios: particulares propietarios empadronados en la Comunidad de Madrid (vale segunda residencia; inquilinos excluidos) y, novedad, comunidades de propietarios en zonas comunes. Sustitución de ventanas/cerramientos preexistentes, mínimo 2 m² de vidrio, instalación por **empresa adherida**, componentes dados de alta en la sede del plan.
- **[DATO]** Trámite: la empresa instaladora adherida crea el expediente y cumplimenta inicialmente la solicitud; firma doble (instalador + solicitante); subsanación en 10 días hábiles; si en ~40 días no se sube la documentación tras validación, requerimiento y posible liberación del incentivo.
- **[NO VERIFICADO]** Una fuente secundaria afirma que una corrección de 21-12-2026 permite que también presente el particular o un representante. Antes de usar comercialmente quién tramita, leer la corrección en el BOCM. La instalación, en todo caso, debe hacerla una empresa adherida.

### 5.2 Edición anterior: escala real

- **[DATO]** Edición anterior (convocatoria 2024) cerrada con fondos agotados: https://www.fenercom.com/actuacion/plan-renove-ventanas-2024-comunidad-madrid/
- **[DATO]** Balance comunicado por la Comunidad de Madrid vía ASEFAVE: **3.152 viviendas, 17.539 ventanas sustituidas, 20.620 m² de vidrio, 3,08 M€ en ayudas, 23,35 M€ de facturación asociada, inversión media 7.410 €/vivienda**. https://www.notadigital.es/asefave-destaca-el-plan-renove-de-ventanas-de-madrid-como-ejemplo-de-impulsar-con-exito-la-rehabilitacion/
- **[INFERENCIA aritmética]** Con presupuesto nuevo similar (3,24 M€) y ayuda media similar (~977 €/actuación), cabrían del orden de 3.300 actuaciones y ~24–25 M€ de facturación asociada. No es previsión oficial: las comunidades de propietarios pueden cambiar medias y ritmo.
- **[INFERENCIA]** La ayuda media (~977 €) es ~13% del ticket medio (7.410 €). El plan acelera la decisión y da motivo de contacto; no paga la obra. Encaja vender seguimiento de presupuestos, no «tramitación de subvenciones» como producto único. **VISTO no promete la concesión de la ayuda** (depende de fondos, orden de registro y cumplimiento).

### 5.3 Lista pública FENERCOM

- **[DATO]** La ficha oficial 2026 incluye «Listados de instaladores y materiales — Consulta los registros públicos del plan» e información para empresas instaladoras/suministradoras: https://www.fenercom.com/actuacion/plan-renove-de-ventanas-2026/
- **[DATO]** En 2024 las bases obligaban a FENERCOM a publicar «el listado actualizado de Empresas Suministradoras e Instaladoras Adheridas»: https://www.fenercom.com/wp-content/uploads/2024/12/Convocatoria-Plan-Renove-Ventanas_signed.pdf
- **[DATO, fuente local]** Medio local (11-12-2026): en San Sebastián de los Reyes figuran **cinco instaladoras adheridas** en el listado FENERCOM, remitiendo al directorio regional para Alcobendas: https://www.lamoraleja.com/2026/12/11/ayuda-cambiar-ventanas-alcobendas-sanse/
- **[NO VERIFICADO] Número total de empresas adheridas en la edición 2026.** El listado vive en la sede electrónica; no se ha creado cuenta ni accedido con certificado. Cualquier cifra total debe salir de contar el listado oficial, no de estimarla. Tampoco está verificado qué datos de contacto muestra cada ficha.
- **[INFERENCIA]** La lista vale como **universo cualificado y timing**, no como permiso de contacto: email/WhatsApp comercial en frío sin consentimiento es el punto débil legal en España (LSSI art. 21, §8). La misma lista es visible para cualquier competidor: la ventaja es llegar en enero con oferta concreta, no tener la lista.

### 5.4 Ticket y mercado

- **[DATO]** Inversión media Plan Renove anterior: 7.410 €/vivienda. Ticket de trabajo para la oferta: 3.000–8.000 € por vivienda.
- **[ESTIMACIÓN]** Guías 2026: piso 3 dormitorios 2.800–4.200 € PVC / 3.400–5.000 € aluminio RPT (sin IVA en esa guía); otra guía: 2 dormitorios 2.500–6.000 €, 3 dormitorios 4.000–9.000 € con instalación e IVA; Habitissimo 150–400 €/m². Fuentes en el informe de verificación.
- **[INFERENCIA]** 290 € ≈ 4% de un ticket medio; 900 € ≈ 12%. Una obra rescatada cubre la entrada varias veces en facturación (no es lo mismo que en beneficio: el margen del instalador no está verificado públicamente).
- **[DATO cualitativo]** El dolor «presupuestos abiertos sin seguimiento» está descrito por terceros del sector reformas/ventanas (secuencias D+2/D+7/D+15/D+30, presupuestos en hoja de cálculo/correo/WhatsApp, «una venta de ventanas dura meses y pasa por muchas manos»). **Ninguna fuente pública verifica** que las adheridas de Madrid tengan de media 40 presupuestos abiertos ni que paguen 290 € por reactivarlos: la cifra «40» es hipótesis de trabajo, primer número a validar hablando.

### 5.5 Competencia

- **[DATO]** Software vertical de cerramientos/ventanas ya existe (ERP con CRM, oportunidades, seguimiento, agenda de mediciones) y CRM genéricos para pymes parten de ~14 €/usuario/mes. Fuentes en el informe de verificación.
- **[INFERENCIA]** 99–290 €/mes solo se defiende como **servicio hecho** (poner al día, estados, fechas, responsables, control semanal), nunca como software. La diferenciación es ejecución + nicho + fecha, no la idea.

---

## 6. La decisión: VISTO en ventanas-Madrid, ene–ago 2027

**Playa de desembarco:** instaladoras de ventanas/cerramientos de sustitución en la Comunidad de Madrid, con prioridad a adheridas FENERCOM y escaparate cercano Alcobendas/Sanse/Madrid norte. **Expansión posterior:** cerramientos y hogar de ticket alto (clima, reformas selectivas) en España, vendiendo seguimiento sin depender de una ayuda que fuera de Madrid no existe igual.

**Sistema exacto que se vende** (detalle en la oferta): entradas WhatsApp/teléfono/web/portal/tienda → ficha única → responsable → próxima acción → aviso 48 h → medición → presupuesto → seguimiento D+2/D+7/D+14 → decisión → fabricación/instalación → reseña/reactivación. Herramientas gratuitas o del cliente, QA y límites de soporte escritos.

**Por qué esta decisión y no la del ranking en bruto:**

| Criterio | Ventanas-Madrid 2027 | Academias | Inmobiliarias | Clínicas | B2B SaaS |
|---|---|---|---|---|---|
| Urgencia fechada ene-2027 | Sí (plan, orden de llegada) | Estacional sep/ene | No | No | No |
| Lista pública cualificada | Sí (FENERCOM) | No | No | No | No |
| Ticket que ancla 290–900 € | 7.410 € media documentada | Mensual bajo | Operación altísima | Tratamiento alto | Variable |
| Score simulación | 4,3 (8/12) | 11,2 | 10,9 | 10,2 / 8,4 | 9,8 |
| Riesgo principal | Dependencia del plan; dolor por validar | Techo/ticket bajo | CRM/portales/competencia | Datos salud/confianza | Sin urgencia ni lista; CRM baratos |
| Ventaja local Alcobendas | Alta | Media | Media-alta | Alta/media-alta | Nula |

**[INFERENCIA]** Academias gana la simulación pero con techo bajo para la ambición declarada (facturar mucho en 2027, posible proyecto de vida). Inmobiliarias es el rival serio y queda como pivote nº 1. Clínicas exige confianza y datos sensibles sin casos previos. B2B no tiene fecha ni lista. Ventanas-Madrid es la única opción con **fecha + lista + ticket + ventaja local** a la vez, y su ventana de validación caduca sola el 31/08/2027: si no funciona, se sabe pronto y barato.

---

## 7. Riesgos

1. **Dependencia de la subvención.** Presupuesto cerrado y fecha fin. Si VISTO se vende como «clientes del Plan Renove», muere con los fondos. Se vende seguimiento; el plan es módulo temporal (firmas, subsanaciones, documentación).
2. **Saturación del instalador en el pico.** En enero puede sobrar demanda y faltar manos: quien está saturado no compra más presupuestos, compra orden —o nada hasta septiembre—. Diagnosticar antes de vender; no prometer volumen a quien no puede ejecutar.
3. **Dolor no validado.** «40 presupuestos abiertos» es hipótesis. Puede que tengan <10, que ya los sigan bien o que no acepten que un tercero trate a sus clientes.
4. **Lista pequeña o sin datos de contacto útiles.** Nº total de adheridas 2026 no verificado. Sin conteo oficial, cualquier meta de clientes es inventada.
5. **Legal de captación y datos.** LSSI frío (email/WhatsApp), RGPD encargo de tratamiento para datos de clientes finales, no prometer concesión de ayuda. Detalle y checklist en la oferta.
6. **Competencia de software barato.** CRM desde ~14 €/usuario/mes y ERP vertical: el precio solo se defiende como servicio.
7. **Capacidad de Nathan.** Grado superior, días liados, sin equipo. El control de 290 €/mes solo escala si el trabajo semanal por cliente es pequeño y medible. La simulación dice que horas y constancia mandan más que el nicho.
8. **Credibilidad sin casos.** Fundador de 18 años, online-first, sin referencias: antídotos son escaparate con fechas reales, entrada pequeña y cerrada, diagnóstico con números del propio instalador y demo ficticia honesta.
9. **Fuera de Madrid se pierde la palanca.** Cada comunidad tiene programas propios; deducciones IRPF 20/40% en vivienda caducan el 31-12-2026. La expansión se vende por seguimiento, no por ayuda.
10. **Abandono.** En simulación, abandono en ventanas 49,3% [SUPUESTO]. El antídoto no es otro nicho: es captación sostenida 6 meses y criterios de pivote escritos antes de empezar.

---

## 8. Legal (resumen; checklist completo en la oferta)

- **[DATO, fuentes jurídicas secundarias]** Art. 21 LSSI: prohibidas comunicaciones publicitarias por email/medio electrónico equivalente (incluye WhatsApp/SMS según interpretación recogida) sin solicitud o autorización previa, también en B2B, salvo relación contractual previa similar con oposición fácil. La llamada B2B relacionada con su actividad tiene otro régimen (identificación, motivo, oposición).
- **[INFERENCIA]** La lista FENERCOM no autoriza email/WhatsApp en frío. Captación: llamada B2B preparada, inbound, contenido/anuncios con consentimiento, recomendaciones, presencial Madrid como plus.
- Datos de clientes finales del instalador: contrato de encargo de tratamiento RGPD, base legal del instalador, minimización, no reutilizar para otros fines.
- No tramitar ni prometer la subvención como promesa comercial. Verificar alta/fiscalidad/contrato antes de cobrar o contactar. Esto no es asesoramiento legal: revisión profesional antes de operar.

---

## 9. Sensibilidad: qué tumbaría a VISTO y cuándo pivotar

### 9.1 Qué tumba la hipótesis (a comprobar hablando, no en fuentes públicas)

1. Las adheridas no tienen presupuestos abiertos en volumen (p. ej. <10) o ya los siguen bien.
2. En enero están saturadas de obra y rechazan cualquier sistema hasta septiembre.
3. No aceptan que un tercero trate/contacte a sus clientes ni pagan 290 € por poner orden.
4. El listado oficial, al contarlo, es tan pequeño en Madrid que no da para las primeras decenas de conversaciones cualificadas.
5. Los fondos se agotan muy pronto y el motivo fechado desaparece antes de validar (el sistema seguiría vendible, pero sin viento de cola).

### 9.2 Criterios de pivote (decidir con datos, fechas orientativas)

- **Seguir en ventanas** si en las primeras conversaciones cualificadas aparece dolor repetido (presupuestos abiertos sin próximo paso) y al menos una entrada de 290 € pagada o compromiso firme equivalente. Escalar dentro de Madrid y preparar expansión a cerramientos/hogar ticket alto.
- **Pivotar a inmobiliarias** (rival nº 1, score 10,9) si ventanas no valida dolor/precio pero sí hay acceso a dueños y capacidad de venta: oferta de velocidad de respuesta a portales + seguimiento post-visita, sin prometer captación. También es el destino si Nathan gana horas/red local (contrafactuales de la simulación).
- **Pivotar a clínicas** (estéticas 10,2 / dentales 8,4) si aparece acceso cálido a una clínica independiente/mini-cadena y se puede vender capa comercial sin tocar historia clínica, con RGPD reforzado y sin consejo clínico automatizado.
- **Pivotar a clima/solar** si el clúster hogar valida pero ventanas se satura o el plan muere: mismo sistema, ticket mayor, ciclo más largo y actores mayores; vender antes del pico estacional, no durante.
- **Pivotar a B2B/ecommerce-SaaS** solo con casos y prueba social: es el mejor techo y el peor arranque. Vía intermedia: subcontratar implantaciones para agencias que ya captan.
- **Academias** queda como vía de facturación temprana pequeña si el objetivo cambia a «primer euro rápido» asumiendo techo bajo y estacionalidad.

Regla: un pivote se decide tras conversaciones reales registradas (número, dolor, precio, objeción), no tras una semana mala. Abandono del proyecto ≠ pivote de nicho: la simulación castiga sobre todo dejar de captar.

---

## 10. Fuentes principales

- Simulación: `99-datos/simulacion_gigante_nichos_20261228.md` (+ JSON y script en `99-datos/`).
- Verificación ventanas: `02-investigacion-negocios/2026-12-28-verificacion-ventanas-plan-renove-fenercom.md`.
- Local: `02-investigacion-negocios/2026-12-28-investigacion-local-alcobendas-madrid-norte.md`.
- Demanda online: `02-investigacion-negocios/2026-12-28-demanda-publica-online-nichos.md`.
- FENERCOM Plan Renove de Ventanas 2026: https://www.fenercom.com/actuacion/plan-renove-de-ventanas-2026/
- BOCM 09/12/2026: https://bocm.es/boletin/CM_Orden_BOCM/2026/12/09/BOCM-20261209-17.PDF
- FENERCOM edición 2024: https://www.fenercom.com/actuacion/plan-renove-ventanas-2024-comunidad-madrid/
- Balance edición anterior vía ASEFAVE: https://www.notadigital.es/asefave-destaca-el-plan-renove-de-ventanas-de-madrid-como-ejemplo-de-impulsar-con-exito-la-rehabilitacion/
- Alcobendas/Sanse medio local: https://www.lamoraleja.com/2026/12/11/ayuda-cambiar-ventanas-alcobendas-sanse/
- Oferta VISTO: `03-oferta-y-ventas/2026-12-28-oferta-agencia-ganadora.md` · Visual: `00-bases/2026-12-28-agencia-ganadora.html` · Demo ficticia: `04-demo-y-automatizaciones/demo-agencia-ganadora/`
