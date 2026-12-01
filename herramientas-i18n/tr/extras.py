# Textos que no están en el cuerpo: <title>, meta description, mensaje de WhatsApp,
# asunto del email (solo CA; en EU se quedan en castellano, decisión de Jose 01/12)
# y textos que salen del CSS.
EXTRA = {
 'home': {
  'meta': {
   'title': {'ca': "Dr. Grandel Espanya · Cosmètica professional alemanya per a centres d'estètica",
             'eu': "Dr. Grandel Espainia · Kosmetika profesional alemana estetika-zentroentzat"},
   'description': {'ca': "Dr. Grandel, cosmètica professional alemanya des de 1947, per a centres d'estètica a Espanya: Timeless, Ampoule Selection i Pro Collagen, amb formació i suport directe.",
                   'eu': "Dr. Grandel, 1947tik kosmetika profesional alemana, Espainiako estetika-zentroentzat: Timeless, Ampoule Selection eta Pro Collagen, prestakuntzarekin eta laguntza zuzenarekin."}},
  'wa': {'ca': "Hola Jose Antonio, tinc un centre d'estètica i m'interessa treballar Dr. Grandel."},
  'mail': {'ca': "Dr. Grandel · informació per al meu centre"},
  'vars': {'--past': {'es': " · ya celebrado", 'ca': " · ja celebrat", 'eu': " · eginda"}},
  'css': [('content:" · ya celebrado"', 'content:var(--past," · ya celebrado")')],
 },
 'tml': {
  'meta': {
   'title': {'ca': "Timeless de Dr. Grandel · Línia antiedat professional per a centres d'estètica",
             'eu': "Dr. Grandel-en Timeless · Zahartzearen aurkako lerro profesionala estetika-zentroentzat"},
   'description': {'ca': "Timeless de Dr. Grandel: la línia antiedat professional amb extracte de gemmes de faig. Protocol de cabina, 10 referències de venda i suport directe a Espanya.",
                   'eu': "Dr. Grandel-en Timeless: zahartzearen aurkako lerro profesionala, pago-kimuen estraktuarekin. Kabina-protokoloa, salmentarako 10 erreferentzia eta laguntza zuzena Espainian."}},
  'wa': {'ca': "Hola Jose Antonio, sóc professional de l'estètica i m'interessa treballar Timeless de Dr. Grandel."},
  'mail': {'ca': "Timeless de Dr. Grandel · informació professional"},
 },
 'amp': {
  'meta': {
   'title': {'ca': "Ampoule Selection de Dr. Grandel · Ampolles professionals per a centres d'estètica",
             'eu': "Dr. Grandel-en Ampoule Selection · Anpoila profesionalak estetika-zentroentzat"},
   'description': {'ca': "Les ampolles de Dr. Grandel, pioners des de 1957: 16 referències, format cabina de 12 ampolles, protocol, prescripció per cures i suport directe a Espanya per a centres d'estètica.",
                   'eu': "Dr. Grandel-en anpoilak, 1957tik aitzindariak: 16 erreferentzia, 12 anpoilako kabina-formatua, protokoloa, kuraka errezetatzea eta laguntza zuzena Espainian estetika-zentroentzat."}},
  'wa': {'ca': "Hola Jose Antonio, sóc professional de l'estètica i m'interessa treballar les ampolles de Dr. Grandel."},
  'mail': {'ca': "Ampolles Dr. Grandel · informació professional"},
 },
 'pc': {
  'meta': {
   'title': {'ca': "Pro Collagen de Dr. Grandel · Línia de fermesa professional per a centres d'estètica",
             'eu': "Dr. Grandel-en Pro Collagen · Tinkotasun-lerro profesionala estetika-zentroentzat"},
   'description': {'ca': "Pro Collagen de Dr. Grandel: la línia de fermesa que indueix el col·lagen propi de la pell. Protocol de cabina de 50 minuts, 5 referències de venda amb resultats mesurats i suport directe a Espanya.",
                   'eu': "Dr. Grandel-en Pro Collagen: azalaren kolageno propioa sustatzen duen tinkotasun-lerroa. 50 minutuko kabina-protokoloa, emaitza neurtuak dituzten salmentarako 5 erreferentzia eta laguntza zuzena Espainian."}},
  'wa': {'ca': "Hola Jose Antonio, sóc professional de l'estètica i m'interessa treballar Pro Collagen de Dr. Grandel."},
  'mail': {'ca': "Pro Collagen de Dr. Grandel · informació professional"},
 },
}
