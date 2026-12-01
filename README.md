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
