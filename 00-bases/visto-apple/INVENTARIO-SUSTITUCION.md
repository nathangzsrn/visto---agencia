# Inventario de archivos actuales a sustituir o conservar

Fecha: 2026-12-28  
Objetivo: cuando Claude entregue la estética Apple/cielo, saber qué pieza nueva sustituye a cuál sin borrar historia ni romper enlaces.

## Sustituir visualmente cuando la versión Apple pase QA

| Pieza actual | Sustitución esperada | Destino integración |
|---|---|---|
| `00-bases/2026-12-28-visto-landing.html` | Landing VISTO Apple claro/oscuro | `00-bases/visto-apple/02-landing/` y luego enlace principal |
| `00-bases/2026-12-28-informe-nocturno-visto.html` | Informe nocturno VISTO Apple visual | `00-bases/visto-apple/04-informes/` |
| `00-bases/2026-12-28-agencia-ganadora.html` | Visual premium anterior, estética taller/cristal | Conservar como historia; no enlace principal si landing Apple pasa QA |
| `04-demo-y-automatizaciones/demo-agencia-ganadora/index.html` | Demo tablero VISTO Apple claro/oscuro | `00-bases/visto-apple/03-demo/` o demo principal tras QA |
| `04-demo-y-automatizaciones/demo-agencia-ganadora/README.md` | Guion demo actualizado a nueva demo | Junto a demo Apple |
| `03-oferta-y-ventas/2026-12-28-oferta-agencia-ganadora.md` | Oferta/one-pager/propuesta con estética Apple | `00-bases/visto-apple/05-ventas/`; conservar MD como fuente de contenido |
| `03-oferta-y-ventas/2026-12-28-sistema-comercial-visto.md` | Sistema comercial maquetado si Claude lo entrega | `05-ventas/`; conservar MD fuente |
| `00-bases/2026-12-28-plan-enero-visto.md` | Plan enero visual si entra en informe | `04-informes/`; conservar MD fuente |

## Conservar como contenido/fuente, no sustituir por estética

- `00-bases/2026-12-28-analisis-gigante-nicho-local.md` — análisis nicho/zona.
- `00-bases/2026-12-28-informe-nocturno-visto.md` — fuente textual del informe.
- `02-investigacion-negocios/2026-12-28-prospectos-visto.csv` — 60 prospectos NO CONTACTAR.
- `02-investigacion-negocios/2026-12-28-prospectos-visto.md` — lectura de prospectos.
- `02-investigacion-negocios/2026-12-28-validacion-visto.md` — criterios pasa/no pasa.
- `02-investigacion-negocios/2026-12-28-comprobacion-nombre-visto.md` — riesgos de marca.
- `02-investigacion-negocios/2026-12-28-verificacion-ventanas-plan-renove-fenercom.md` — fuentes Renove/FENERCOM.
- `03-oferta-y-ventas/2026-12-28-mensajes-prospectos-visto.md` — textos sin enviar; no convertir en envío.
- `03-oferta-y-ventas/2026-12-28-checklist-legal-fiscal-visto.md` — bloqueante legal-fiscal.
- `03-oferta-y-ventas/2026-12-28-guia-plan-renove-instaladoras.md` — guía sin promesas de ayuda.
- `04-demo-y-automatizaciones/datos-demo-visto-40.json` — datos ficticios demo.
- `04-demo-y-automatizaciones/2026-12-28-plantillas-seguimiento-instaladoras.md` — plantillas.
- `04-demo-y-automatizaciones/2026-12-28-qa-demo-visto.md` — QA demo anterior.

## Historia que no se borra

- Debates en `01-debates-claude/` y decisiones de nombres descartados en `06-decisiones/`.
- Galce y Buen Cierre quedan solo como notas históricas de descarte.
- Seis agencias ejemplo y análisis previos quedan como registro de decisión.
- Muestras de anuncios en `04-demo-y-automatizaciones/muestras/` quedan en segundo plano; no son la estética VISTO.

## Pendientes que la estética no resuelve

- Comprobación OEPM/EUIPO/TMview, BORME/Registro Mercantil, dominios y redes antes de uso comercial serio.
- Revisión legal-fiscal antes de contactar o cobrar.
- Horas semanales reales de Nathan, aceptación de llamadas B2B y fecha de ordenador.
- Precios con/sin IVA cerrados.
- Autorización expresa de Nathan antes de cualquier contacto.
