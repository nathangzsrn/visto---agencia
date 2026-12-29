# QA — Demo VISTO (40 presupuestos ficticios)

**Fecha:** 28-12-2026 · **Demo:** `demo-agencia-ganadora/index.html` · **Datos:** `datos-demo-visto-40.json` (100 % ficticios, generados para la demo; sin datos reales, sin red, sin guardado).

## Qué se mejoró

- De 10 a **40 presupuestos ficticios** (G-001…G-040), la misma cifra que la entrada de 290 € («poner al día hasta 40»).
- **Avisos 48 h** (sin movimiento ≥48 h) y **avisos críticos 7 días** (≥168 h), con filtros propios y métricas separadas.
- **Estados completos** con contador por estado: solicitud nueva → visita de medición → medición hecha → presupuesto enviado → en seguimiento → ganado / perdido con motivo (precio, plazo, sin respuesta).
- **Informe de viernes** calculado en vivo: abiertos, valor en juego, vencidos 48 h/7 días, sin responsable, ganados/perdidos, expedientes del plan pendientes y los 5 presupuestos más antiguos abiertos. Se recalcula al registrar contactos.
- **Checklist de documentos Plan Renove** interactiva (7 puntos: alta en sede, firma doble, factura/pago en plazo, subsanación 10 días hábiles, documentación ~40 días, ventana de solicitud 13/01/2027–31/08/2027) con la cautela visible de no prometer la ayuda.
- Filtros por responsable y estado, buscador (incluye referencia G-00X), filtro «Plan Renove pendiente», contador de filas mostradas y tabla con scroll horizontal en móvil.
- «Registrar contacto» asigna responsable si faltaba, apaga el aviso y avanza D+2 → D+7 → D+14 → decisión; también avanza medición → presupuesto → seguimiento.

## Verificación de datos (sin duplicados)

| Comprobación | Resultado |
|---|---|
| Total de presupuestos | 40 |
| IDs únicos (G-001…G-040) | 40/40 |
| Clientes ficticios únicos | 40/40 |
| Tuplas únicas zona + huecos + importe | 40/40 |
| Abiertos | 33 |
| Valor en juego (abiertos) | 315.580 € |
| Avisos 48 h | 23 |
| Críticos 7 días | 7 |
| Abiertos sin responsable | 6 |
| Ganados / perdidos con motivo | 4 / 3 |
| Expedientes Plan Renove con firma/subsanación/documentación pendientes | 15 |

Estados: presupuesto enviado 12 · en seguimiento 8 · medición hecha 5 · solicitud nueva 4 · visita de medición 4 · ganado 4 · perdido 3 (precio, plazo, sin respuesta).

## Verificación técnica

- HTML autónomo sin dependencias ni red; JS con `structuredClone`, filtros y render en cliente.
- Comprobación automática de sintaxis JS y de presencia de secciones (métricas, informe de viernes, checklist, filtros 48 h/7 días) ejecutada el 28-12-2026 — ver registro de la tarea.
- Estética sectorial: perfil lacado, junta negra, canto de vidrio verde pálido y cinta de medir amarilla. Sin degradados morados, sin robots, sin estética IA.

## Límites y honestidad

- Decir siempre que la demo es ficticia antes de enseñarla; ningún importe es un caso real.
- No prometer obras, clientes del Plan Renove ni concesión de ayudas.
- Antes de usarla con un prospecto real: checklist legal-fiscal de la oferta (§10) y autorización de Nathan para contactar.
