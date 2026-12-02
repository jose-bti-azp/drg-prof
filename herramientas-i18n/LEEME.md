# Herramientas de traducción (uso de Claude)

Sirven para las 4 webs B2B: www (drg-prof, prefijo `home`), Timeless (lnd-prof-grandel-tmls, `tml`), ampollas (drg-lnd-amp-b2b, `amp`) y Pro Collagen (drg-procol-b2b, `pc`).

Cuando el equipo cambia el castellano en beta:
1. Clonar el repo en su rama de prueba (beta; v2 en Timeless).
2. `python3 tools/sync_tr.py report <prefijo> <carpeta-del-repo>` → lista textos cambiados, nuevos y borrados (y deja `work/<prefijo>.pending.json`; crear antes la carpeta `work/` junto a `tools/`).
3. Escribir un patch JSON `{"clave": ["CA", "EU"], ...}` con todas las claves pendientes.
4. `python3 tools/sync_tr.py apply <prefijo> <carpeta-del-repo> patch.json` → actualiza `index.html` (marca los textos nuevos), `js/i18n.js` y `js/i18n-es.json`.
5. Revisar en el navegador en ES, CA y EU, subir a la rama de prueba (según las reglas de Jose) y sincronizar el Previsualizador.

Otras: `tools/mark.py` (marca textos con data-i18n; incremental), `tools/runtime.js` (código del selector, se copia dentro de js/i18n.js), `tr/` (memoria de traducción de la versión inicial, `tm_es.json` + `b*.py`, y `extras.py` con título, descripción y mensajes).
Criterios: tuteo en CA; «zu» en EU; nombres de producto sin traducir; mismas etiquetas HTML que el castellano.

## Fuentes compartidas del Previsualizador (panel_fuentes.py)

El panel «Previsualizador Webs» admite como máximo 512 archivos. Las tipografías
(Cormorant Garamond y Jost) se guardan una sola vez en la carpeta raíz `fuentes/`
del panel; esta carpeta `herramientas-i18n/fuentes/` tiene la misma copia.

Antes de subir una web al panel (copia en /home/claude/out/sites/<código>/):

    python3 herramientas-i18n/tools/panel_fuentes.py /home/claude/out/sites

Quita de la copia las fuentes idénticas a las compartidas y cambia sus rutas en
los .html/.css/.js para que apunten a `fuentes/` de la raíz del panel. Las webs
publicadas (GitHub Pages) no cambian: solo afecta a la copia del panel.
Nunca borres la carpeta raíz `fuentes/` del panel.
