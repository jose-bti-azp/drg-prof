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
- Cada texto traducible lleva `data-i18n="clave"` (o `data-i18n-alt` / `data-i18n-aria` para atributos). La clave une el texto del HTML con su traducción.
- **Si cambias un texto en castellano, cambia también su traducción en `js/i18n.js`** (busca la clave). Si no, en CA/EU seguirá saliendo el texto antiguo.
- Un texto nuevo sin `data-i18n` se verá en castellano en los tres idiomas hasta que se añada su clave y su traducción.
- El idioma se elige con los botones ES · CA · EU de la cabecera, con `?lang=ca` / `?lang=eu` en la dirección, o se recuerda el último elegido en ese navegador.
- Los enlaces a las otras webs `*.dr-grandel.es` añaden `?lang=` automáticamente para mantener el idioma.
- Mensajes ya escritos de WhatsApp y asunto del email: en catalán para CA; en castellano para ES y EU.
- El aviso legal solo está en castellano.
