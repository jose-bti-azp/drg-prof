#!/usr/bin/env python3
"""Genera index.html (con selector) + js/i18n.js en cada repo.
Uso: build.py home tml amp pc   (las que se quieran)"""
import sys, json, glob, re, importlib.util, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = {'home':'drg-prof','tml':'lnd-prof-grandel-tmls','amp':'drg-lnd-amp-b2b','pc':'drg-procol-b2b'}

def load_py(path, name):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

tm_es = json.load(open(f'{BASE}/work/tm_es.json'))
TM = {}
for f in sorted(glob.glob(f'{BASE}/tr/b*.py')):
    T = load_py(f, os.path.basename(f)[:-3]).T
    for i,(ca,eu) in T.items():
        es = tm_es[i][1]
        TM[es] = (ca, eu)
EXTRA = load_py(f'{BASE}/tr/extras.py','extras').EXTRA

CSS = """
/* selector de idioma (ES · CA · EU) */
.nav ul{gap:22px;font-size:16px;letter-spacing:.03em}
.brand .tl{letter-spacing:.18em}
@media (max-width:1199px){.nav ul{display:none}}
.nav-r{display:flex;align-items:center;gap:12px}
.lang-sel{display:flex;gap:3px;position:relative}
.lang-sel button{font-family:var(--sans);font-size:15px;font-weight:600;letter-spacing:.06em;min-width:40px;white-space:nowrap;height:36px;padding:0 8px;border-radius:999px;border:1.5px solid var(--green);background:transparent;color:var(--green);cursor:pointer;line-height:1}
.lang-sel button[aria-pressed="true"]{background:var(--green);color:#fff}
.lang-sel button:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
@media (max-width:600px){
  .brand .sep,.brand .tl{display:none}
  .brand img.wm{height:18px}
  .nav-r{gap:10px}
  .nav .btn{padding:10px 16px;font-size:15px}
  .lang-sel{display:block;width:62px;height:36px}
  .lang-sel button{position:absolute;left:0;top:0;width:62px;display:none}
  .lang-sel button[aria-pressed="true"]{display:block}
  .lang-sel button[aria-pressed="true"]::after{content:" ▾";font-size:15px}
  .lang-sel.open button{display:block;background:var(--cream);color:var(--green)}
  .lang-sel.open button[aria-pressed="true"]{background:var(--green);color:#fff}
}
"""
SEL = """<div class="nav-r">
      <div class="lang-sel" role="group" aria-label="Idioma · Idioma · Hizkuntza">
        <button type="button" data-lang="es" aria-pressed="true" lang="es" title="Castellano">ES</button>
        <button type="button" data-lang="ca" aria-pressed="false" lang="ca" title="Català">CA</button>
        <button type="button" data-lang="eu" aria-pressed="false" lang="eu" title="Euskara">EU</button>
      </div>
      """

def build(k):
    repo = f'{BASE}/{REPO[k]}'
    html = open(f'{BASE}/work/{k}.html', encoding='utf-8').read()
    strings = json.load(open(f'{BASE}/work/{k}.json', encoding='utf-8'))
    ca, eu, miss = {}, {}, []
    for key, es in strings.items():
        t = TM.get(es.strip())
        if t is None:
            if re.search(r'[A-Za-zÀ-ÿ]', re.sub(r'<[^>]+>','',es)): miss.append(es[:60])
            continue
        if t[0] is not None and t[0] != es.strip(): ca[key] = t[0]
        if t[1] is not None and t[1] != es.strip(): eu[key] = t[1]
    ex = EXTRA.get(k, {})
    data = {'meta': ex.get('meta', {}), 'wa': ex.get('wa', {}), 'mail': ex.get('mail', {}), 'vars': ex.get('vars', {}), 'ca': ca, 'eu': eu}
    if not data['vars']: del data['vars']
    runtime = open(f'{BASE}/tools/runtime.js', encoding='utf-8').read()
    os.makedirs(f'{repo}/js', exist_ok=True)
    with open(f'{repo}/js/i18n.js', 'w', encoding='utf-8') as f:
        f.write('/* Traducciones CA y EU de esta página. El castellano está en index.html (data-i18n). */\n')
        f.write('window.DRG_I18N = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n\n')
        f.write(runtime)
    # selector en la cabecera
    a = '<a class="btn btn-gold" href="#contacto"'
    i = html.index(a, html.index('<header')); j = html.index('</a>', i) + 4
    html = html[:i] + SEL + html[i:j] + '\n    </div>' + html[j:]
    html = html.replace('</style>', CSS + '</style>', 1)
    for old, new in ex.get('css', []):
        assert old in html, old; html = html.replace(old, new)
    html = html.replace('</body>', '<script src="js/i18n.js" defer></script>\n</body>', 1)
    open(f'{repo}/index.html', 'w', encoding='utf-8').write(html)
    print(f'{k}: {len(strings)} cadenas · CA {len(ca)} · EU {len(eu)} · sin traducir {len(miss)}')
    for m in miss[:40]: print('   ·', m)

for k in sys.argv[1:]: build(k)
