# Dr. Grandel · Web principal para profesionales (www.dr-grandel.es)

Página de entrada de Dr. Grandel España para centros de estética: portada, novedades (Timeless, Ampoule Selection y Pro Collagen, cada una enlazada a su landing B2B), testimonios en vídeo, tour activo, marca alemana, Dr. Grandel en España y contacto.

## Dónde se ve
- https://www.dr-grandel.es (GitHub Pages desde `main`, dominio en el archivo CNAME). dr-grandel.es, sin www, redirige a www.
- Visible en buscadores desde el paso al dominio (se quitó el `noindex` de la portada; el aviso legal mantiene `noindex, follow`).

## Ramas
- `main`: lo que se publica. Solo la actualiza Claude cuando Jose lo pide, con doble confirmación.
- `beta`: trabajo del equipo (Jose, colaboradoras, diseñadora).

## Notas
- Sin cookies ni analítica; tipografías alojadas en el repo; funciona sin JavaScript.
- Vídeo de testimonios: horizontal en ordenador (Tl0Y6QTegrI) y vertical en móvil (pFIoKDqP9_o). Solo se conecta con YouTube (youtube-nocookie.com) al pulsar play.
- Bloque «TOUR ACTIVO» (comentado en el HTML): las fechas pasadas se atenúan solas y el bloque se oculta cuando pasa la última. Para un tour nuevo, cambiar textos, `data-date`, foto y enlace.
- Citas de testimonios: Samantha (Vintage Esthetic), Carme Ferrer (Centre Estética Capellades) e Isabel (Mimat Estética).

## Idiomas (ES · CA · EU)
- El castellano es el idioma por defecto y está escrito en `index.html`. Catalán y euskera están en `js/i18n.js` (objetos `ca` y `eu`).
- **El equipo solo edita el castellano.** Las traducciones las mantiene Claude: cuando ve cambios en beta, traduce los textos nuevos o cambiados a CA y EU (regla de Jose, 01/12/2026).
- Cada texto traducible lleva `data-i18n="clave"` (o `data-i18n-alt` / `data-i18n-aria`). No hace falta ponerlo en los textos nuevos: Claude lo añade al traducir. Al editar, conviene no borrar ese atributo de los textos que ya lo tienen.
- `js/i18n-es.json` guarda el castellano de cada clave tal como estaba al traducirla; sirve para detectar qué ha cambiado. No hay que tocarlo.
- Mientras un texto nuevo o cambiado no se haya traducido, en CA/EU puede salir el texto antiguo o el castellano.
- El idioma se elige con los botones ES · CA · EU de la cabecera, con `?lang=ca` / `?lang=eu` en la dirección, o se recuerda el último elegido en ese navegador.
- Los enlaces a las otras webs `*.dr-grandel.es` añaden `?lang=` automáticamente para mantener el idioma.
- Mensajes ya escritos de WhatsApp y asunto del email: en catalán para CA; en castellano para ES y EU.
- El aviso legal solo está en castellano.
