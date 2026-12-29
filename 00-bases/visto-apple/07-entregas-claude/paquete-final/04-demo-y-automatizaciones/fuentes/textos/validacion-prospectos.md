# Validación pública de prospectos

> Investigar no es contactar. Una clase A tampoco puede recibir un mensaje hasta tener revisión legal y permiso de Nathan.

## Orden

1. Sacar el listado público de instaladoras adheridas y contar por municipio.
2. Elegir 60 **al azar**. Las mejores darían una imagen falsa del mercado.
3. Abrir web, ficha pública, reseñas y biblioteca de anuncios. Anotar enlace y fecha.
4. Rellenar `plantilla_prospectos.csv`. Lo que no se vea: `nv`.
5. Ejecutar `puntuar_prospectos.py`.
6. Una segunda revisión de 10 fichas. Si cambian más de 2 clases, aclarar la regla y repetir.

## Rúbrica

| Criterio | Puntos |
|---|---|
| Cambia ventanas en viviendas | 15 |
| Independiente y con decisor visible | 10 |
| 12 reseñas o más en 12 meses (5-11: 10; 1-4: 5) | 15 |
| Exposición o tienda | 10 |
| Teléfono de empresa publicado | 10 |
| Anuncios activos | 10 |
| Dos quejas o más por falta de respuesta (una: 8) | 15 |
| No indica cuándo responde | 5 |
| Adherida al Plan Renove | 5 |
| Plazo de instalación de 60 días o menos | 5 |

Restas: seguimiento por software visible, 5. Dos quejas o más por retraso, 10.

| Clase | Puntos | Qué significa |
|---|---|---|
| A | 70 o más | Prioridad futura |
| B | 55-69 | Para aprender primero |
| C | 40-54 | Reserva |
| Descartar | Menos de 40, o franquicia, saturada, inactiva, con oposición o sin teléfono de empresa | Fuera |
| Incompleto | Menos del 70 % comprobado | Revisar |

**Los 15 presupuestos abiertos nunca se ven desde fuera.** Se confirman en la llamada.

## Decisiones con la muestra

| Resultado en 60 | Decisión |
|---|---|
| Más del 50 % saturadas | Mirar clima antes de seguir |
| Entre 35 % y 50 % | Ampliar a 120 |
| Menos del 8 % con quejas de respuesta | El dolor público es débil: replantear |
| Menos de 60 válidas en Madrid | Ventanas no basta como mercado local |

Con 60 fichas el margen de error ronda los 13 puntos. Un 45 % puede ser 32 % o 58 %.

## No guardar

Nombres de dueños o reseñadores, móviles personales, correos con nombre, perfiles personales ni beneficiarios de ayudas. No enviar formularios de prueba.
