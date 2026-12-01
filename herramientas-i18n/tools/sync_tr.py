#!/usr/bin/env python3
"""Mantener CA/EU al día cuando el equipo cambia el castellano en beta.

  sync_tr.py init   <k> <repo>          crea js/i18n-es.json (castellano de referencia) con el estado actual
  sync_tr.py report <k> <repo>          marca textos nuevos y lista cambiados / nuevos / borrados -> work/<k>.pending.json
  sync_tr.py apply  <k> <repo> <patch>  patch = {"clave": ["CA", "EU"], ...}; escribe index.html, js/i18n.js y js/i18n-es.json

js/i18n-es.json guarda el castellano de cada clave en el momento de traducirla: si el HTML cambia,
la clave aparece como «cambiada» y hay que retraducirla."""
import sys, os, re, json, subprocess
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RX = re.compile(r'window\.DRG_I18N = (\{.*?\n\});\n', re.S)

def load_js(repo):
    s = open(f'{repo}/js/i18n.js', encoding='utf-8').read()
    m = RX.search(s); return json.loads(m.group(1))

def save_js(repo, data):
    runtime = open(f'{BASE}/tools/runtime.js', encoding='utf-8').read()
    with open(f'{repo}/js/i18n.js', 'w', encoding='utf-8') as f:
        f.write('/* Traducciones CA y EU de esta página. El castellano está en index.html (data-i18n). */\n')
        f.write('window.DRG_I18N = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n\n')
        f.write(runtime)

def mark(k, repo):
    out = f'{BASE}/work/{k}.beta.html'; sj = f'{BASE}/work/{k}.beta.json'
    subprocess.check_call(['python3', f'{BASE}/tools/mark.py', f'{repo}/index.html', out, sj, k], stdout=subprocess.DEVNULL)
    return out, json.load(open(sj, encoding='utf-8')), json.load(open(sj.replace('.json', '.new.json')))

def norm(s): return re.sub(r'\s+', ' ', s).strip()

def main():
    cmd, k, repo = sys.argv[1:4]
    if cmd == 'init':
        _, strings, new = mark(k, repo)
        assert not new, f'Hay textos sin marcar: {new}'
        json.dump(strings, open(f'{repo}/js/i18n-es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('referencia creada:', len(strings), 'claves'); return
    ref = json.load(open(f'{repo}/js/i18n-es.json', encoding='utf-8'))
    data = load_js(repo)
    out, strings, new = mark(k, repo)
    letters = lambda s: re.search(r'[A-Za-zÀ-ÿ]', re.sub(r'<[^>]+>', '', s or ''))
    changed = [x for x in strings if x in ref and norm(strings[x]) != norm(ref[x])]
    added = [x for x in strings if x not in ref and letters(strings[x])]
    removed = [x for x in ref if x not in strings]
    if cmd == 'report':
        pend = []
        for x in changed: pend.append({'key': x, 'tipo': 'cambiado', 'es_antes': ref[x], 'es': strings[x], 'ca': data['ca'].get(x), 'eu': data['eu'].get(x)})
        for x in added: pend.append({'key': x, 'tipo': 'nuevo', 'es': strings[x]})
        json.dump({'pendientes': pend, 'borrados': removed}, open(f'{BASE}/work/{k}.pending.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{k}: {len(changed)} cambiados · {len(added)} nuevos · {len(removed)} borrados')
        for p in pend: print(f"  [{p['tipo']}] {p['key']}: {p['es'][:110]}")
        return
    if cmd == 'apply':
        patch = json.load(open(sys.argv[4], encoding='utf-8')) if len(sys.argv) > 4 else {}
        todo = set(changed) | set(added)
        falta = [x for x in todo if x not in patch]
        if falta: sys.exit(f'Faltan traducciones para: {falta}')
        for x, (ca, eu) in patch.items():
            for lang, v in (('ca', ca), ('eu', eu)):
                if v is None or norm(v) == norm(strings.get(x, '')): data[lang].pop(x, None)
                else: data[lang][x] = v
        for x in removed:
            data['ca'].pop(x, None); data['eu'].pop(x, None)
        save_js(repo, data)
        os.replace(out, f'{repo}/index.html')
        json.dump(strings, open(f'{repo}/js/i18n-es.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{k}: aplicado · {len(patch)} traducidas · {len(removed)} borradas')

main()
