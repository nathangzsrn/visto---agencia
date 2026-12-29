# GitHub privado — preparación VISTO

Estado 2026-12-29: estructura local lista; GitHub no está conectado y no se ha subido nada. Nathan pidió reordenar todo; crear/conectar el repositorio requiere su acceso/autorización en GitHub.

## Repositorio previsto

- Nombre sugerido: `visto-agencia` o el que Nathan elija.
- Visibilidad: **privado**.
- Raíz: esta carpeta `workspace/agencia/`.
- Entrada: `README.md` + `INDICE-MAESTRO.md`.

## Sí subir

Bases, decisiones, identidad, landing/demo, presentación, hoja comercial, oferta, textos bloqueados, planes, investigación general, simulaciones y fuentes.

## No subir nunca

- Datos personales o de clientes finales.
- Contratos firmados, facturas, grabaciones, NIF, datos bancarios o contraseñas.
- Listas reales de clientes/presupuestos.
- Secretos, tokens, `.env`.
- Contenido de `05-clientes/` salvo su README.
- Prospectos y mensajes personalizados quedan fuera por prudencia mediante `.gitignore`, aunque el repo sea privado; se conservan localmente.

## Antes del primer push

1. Nathan crea o autoriza crear repo privado y conecta GitHub.
2. Revisar `git status` y confirmar que `.gitignore` excluye lo sensible.
3. Primer commit solo con materiales de proyecto.
4. No publicar web ni contactar empresas por el hecho de subir el repo.
