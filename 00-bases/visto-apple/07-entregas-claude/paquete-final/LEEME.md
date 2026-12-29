# Índice del paquete VISTO

**Terminado** significa construido y revisado, no aprobado para publicar. Todo sigue siendo borrador privado.

| Archivo | Qué es | Estado | Falta |
|---|---|---|---|
| `00-bases/marca/identidad.html` | Manual visual | Terminado | Nombre |
| `00-bases/marca/*.svg`, `*.png`, `firma-email.html` | Logotipos, iconos y firma | Terminado | Nombre y datos reales |
| `00-bases/checklist-legal.md` | Bloqueos y preguntas | Por validar | Profesionales |
| `02-investigacion-negocios/validacion-prospectos.md` | Método y rúbrica | Terminado | 60 fichas de Muse |
| `02-investigacion-negocios/plantilla_prospectos.csv`, `puntuar_prospectos.py`, `prueba_ficticia.csv` | Plantilla y puntuador | Probado con 5 ficticias | Datos reales |
| `03-oferta-y-ventas/hoja-comercial.html`, 2 PDF | Hoja A4 clara y oscura | Terminado | Contacto, titular y nombre |
| `03-oferta-y-ventas/presentacion.html`, 2 PDF | 10 diapositivas | Terminado | Ensayo de Nathan |
| `03-oferta-y-ventas/notas-orador.md` | 3 y 10 minutos | Terminado | Ensayo |
| `03-oferta-y-ventas/oferta-final.md` | Alcance, garantía y límites | Por validar | Abogado y herramienta |
| `03-oferta-y-ventas/textos-no-enviar.md` | Email, WhatsApp, llamada y agencia | **Bloqueado** | Revisión legal y permiso |
| `03-oferta-y-ventas/diagnostico-demo-objeciones.md` | 20 minutos, demo y respuestas | Terminado | Ensayo |
| `04-demo-y-automatizaciones/web/index.html` | Web y tablero | Terminado, sin publicar | Aparatos reales y textos legales |
| `04-demo-y-automatizaciones/resultado_prueba40.csv` | 40 presupuestos ficticios en 4 días | 160 de 160 | Entrega cronometrada |
| `04-demo-y-automatizaciones/fuentes/` | Todo lo necesario para rehacerlo | Terminado | |
| `06-decisiones/decisiones-nathan.md` | 8 preguntas | **Espera a Nathan** | Respuestas |
| `06-decisiones/plan-enero.md`, `pivotes-y-riesgos.md` | Calendario y cambios | Terminado | Datos de Muse |
| `06-decisiones/007-nombre-visto.md` | Avisos sobre el nombre | **Bloqueado** | OEPM, EUIPO y BORME |
| `06-decisiones/008-revision-visual.md` | Pruebas en aparatos | Pendiente | iPhone, Android e impresora |
| `carpeta.html` | Todos los textos en una página | Terminado | |

## Cambiar el nombre

Desde `04-demo-y-automatizaciones/fuentes`:

`python3 montar.py --nombre NUEVO --salida ../../../paquete-nuevo`

Rehace logotipos, web, presentación, hoja, manual y textos. Los PDF se crean aparte con `--pdf`. Después hay que revisar a mano la explicación del símbolo, porque la V nace de «visto», y el documento 007.
