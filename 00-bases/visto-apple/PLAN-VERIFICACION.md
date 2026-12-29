# Plan de verificación VISTO Apple

Fecha: 2026-12-28  
Regla: ninguna pieza se declara lista solo porque Claude la entregue. Pasa QA local o vuelve a corrección.

## 1. Recepción

- [ ] Guardar original en `07-entregas-claude/` con fecha y nombre claro.
- [ ] Anotar en `REGISTRO-ENTREGAS.md`: qué llegó, origen, archivos, peso y destino.
- [ ] Comprobar que no exige pagos, cuentas, registros ni servicios externos para abrirse.
- [ ] Revisar enlaces y assets: locales o con fuente/licencia anotada.

## 2. Contenido comercial

- [ ] Nombre exacto: VISTO.
- [ ] Promesa exacta: «Ningún presupuesto sin próximo paso».
- [ ] Nicho claro: ventanas/cerramientos, presupuestos abiertos, seguimiento.
- [ ] Oferta coherente: 290 € / 900 € / 99 €/mes / 290 €/mes condicionado; IVA no inventado.
- [ ] Sin promesa de ventas, clientes, ayudas ni concesión Plan Renove.
- [ ] Sin apariencia oficial de FENERCOM, Comunidad de Madrid o Plan Renove.
- [ ] Mensajes marcados NO ENVIAR / NO CONTACTAR si aparecen.
- [ ] Sin datos personales de prospectos/clientes finales en piezas visuales.

## 3. Estética claro/oscuro

- [ ] Claro: cielo azul, nubes y sol visibles.
- [ ] Oscuro: luna y estrellas visibles.
- [ ] Interruptor claro/oscuro funciona y recuerda estado si procede.
- [ ] Estilo Apple limpio y visual, no demasiado minimalista.
- [ ] Imágenes protagonistas y sectoriales: ventana, cristal, perfil, junta, tablero.
- [ ] Sin estética IA genérica: nada de robots, degradados morados, cristal borroso decorativo o personas raras.
- [ ] Logo legible en claro, oscuro, móvil y favicon.

## 4. Responsive y accesibilidad

- [ ] Revisar 360 px, 768 px y escritorio.
- [ ] Sin solapes, cortes, scroll horizontal ni botones inaccesibles.
- [ ] Contraste suficiente en claro y oscuro.
- [ ] Texto alternativo en imágenes relevantes.
- [ ] Foco visible y orden de lectura lógico.
- [ ] Tablero/demo legible en móvil.

## 5. Demo funcional

- [ ] 40 presupuestos ficticios únicos.
- [ ] Estados y próximos pasos visibles.
- [ ] Avisos 48 h / 7 días y duplicado bloqueado.
- [ ] Informe de viernes coherente con datos.
- [ ] Checklist Renove sin afirmar cumplimiento.
- [ ] Guion 3 minutos coincide con la demo.

## 6. Archivos y enlaces

- [ ] HTML abre en local sin errores graves de consola.
- [ ] Assets pesan lo razonable y cargan en móvil.
- [ ] Enlaces internos apuntan a archivos existentes.
- [ ] Capturas claro/oscuro guardadas en `99-qa/`.
- [ ] Acta breve en `99-qa/` con pasa/no pasa y correcciones.

## 7. Integración

- [ ] Copiar versión aceptada a su carpeta destino.
- [ ] Actualizar `workspace/agencia/README.md` con enlaces principales Apple.
- [ ] Actualizar `00-bases/BASES.md` con estética vigente.
- [ ] Conservar versiones anteriores como historia; no borrar sin orden de Nathan.
- [ ] Entregar a Nathan enlace exacto a informe/landing/demo, no carpeta genérica.

## Criterio de parada

Si una pieza falla contenido legal, promesa, claro/oscuro o responsive, no se integra como principal. Se registra el fallo, se pide corrección a Claude y se mantiene la versión anterior vigente.
