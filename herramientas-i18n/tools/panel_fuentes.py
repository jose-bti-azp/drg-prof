#!/usr/bin/env python3
"""Fuentes compartidas del panel «Previsualizador Webs».

El panel tiene un máximo de 512 archivos. Casi todas las webs llevan las mismas
tipografías, así que en el panel se guardan UNA sola vez, en la carpeta raíz
`fuentes/`, y cada copia de web (sites/<código>/...) apunta a ellas.

  python3 panel_fuentes.py <carpeta_sites> [<carpeta_fuentes_compartidas>]

<carpeta_sites> es la copia local de las webs tal como irán al panel, por ejemplo
/home/claude/out/sites (dentro: <código>/index.html, <código>/fonts/...).
<carpeta_fuentes_compartidas> (por defecto, la carpeta fuentes/ junto a este
script) tiene las fuentes que ya están en la raíz del panel.

Para cada archivo de fuente de una web que sea IDÉNTICO (mismo sha256) a uno de
las compartidas: lo borra de la copia y cambia en los .html, .css y .js de esa
web la ruta por la relativa a fuentes/ de la raíz del panel. Las fuentes que no
coinciden se quedan en la web tal cual. No toca nada fuera de <carpeta_sites>.

Al subir al panel: no subas los archivos borrados y pon en `remove` las fuentes
de esa web que sigan en el panel (sites/<código>/.../fonts/...).
Imprime un resumen y termina con código 0.
"""
import sys, os, re, hashlib, posixpath

FONT_EXT = ('.woff2', '.woff', '.ttf', '.otf')
TEXT_EXT = ('.html', '.htm', '.css', '.js')

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def main():
    sites = os.path.abspath(sys.argv[1])
    shared_dir = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fuentes')
    shared = {f: sha(os.path.join(shared_dir, f)) for f in os.listdir(shared_dir) if f.endswith(FONT_EXT)}
    # panel root = parent of sites/
    root = os.path.dirname(sites)
    quitadas, cambiados = 0, 0
    for code in sorted(os.listdir(sites)):
        base = os.path.join(sites, code)
        if not os.path.isdir(base):
            continue
        # 1. fuentes de esta web que coinciden con las compartidas
        borrar = {}
        for dp, _, fs in os.walk(base):
            for f in fs:
                p = os.path.join(dp, f)
                if f.endswith(FONT_EXT) and f in shared and sha(p) == shared[f]:
                    borrar[os.path.relpath(p, root).replace(os.sep, '/')] = f
        if not borrar:
            continue
        # 2. reescribir referencias en html/css/js
        rx = re.compile(r'''(?P<pre>url\(\s*['"]?|(?:href|src)\s*=\s*['"])(?P<ref>[^'")\s]*?(?P<name>[\w.-]+\.(?:woff2|woff|ttf|otf)))(?P<q>[?#][^'")\s]*)?''')
        for dp, _, fs in os.walk(base):
            for f in fs:
                if not f.endswith(TEXT_EXT):
                    continue
                p = os.path.join(dp, f)
                rel_dir = posixpath.dirname(os.path.relpath(p, root).replace(os.sep, '/'))
                s = open(p, encoding='utf-8').read()
                def rep(m):
                    ref = m.group('ref')
                    if re.match(r'^[a-z]+:|^//|^/', ref):
                        return m.group(0)
                    target = posixpath.normpath(posixpath.join(rel_dir, ref))
                    if target not in borrar:
                        return m.group(0)
                    new = posixpath.relpath('fuentes/' + borrar[target], rel_dir)
                    return m.group('pre') + new + (m.group('q') or '')
                s2 = rx.sub(rep, s)
                if s2 != s:
                    open(p, 'w', encoding='utf-8').write(s2)
                    cambiados += 1
        for r in borrar:
            os.remove(os.path.join(root, r))
            quitadas += 1
        # carpetas fonts/ vacías
        for dp, ds, fs in sorted(os.walk(base), key=lambda x: -len(x[0])):
            if not os.listdir(dp):
                os.rmdir(dp)
    print(f'fuentes compartidas: {len(shared)} · quitadas de las copias: {quitadas} · archivos reescritos: {cambiados}')

if __name__ == '__main__':
    main()
