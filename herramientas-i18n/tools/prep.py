#!/usr/bin/env python3
"""Desde el index.html de HEAD de cada repo: envuelve en <span> el texto que va antes de un icono SVG
y marca los textos (mark.py). Deja work/<k>.html y work/<k>.json."""
import sys, re, subprocess, os
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO={'home':'drg-prof','tml':'lnd-prof-grandel-tmls','amp':'drg-lnd-amp-b2b','pc':'drg-procol-b2b'}
for k in sys.argv[1:]:
    src=subprocess.check_output(['git','-C',f'{BASE}/{REPO[k]}','show','HEAD:index.html']).decode()
    src=re.sub(r'>(\s*)([^<>\s][^<>]*?[A-Za-zÀ-ÿ][^<>]*?)\s*(<svg)',lambda m:'>'+m.group(1)+'<span>'+m.group(2).strip()+'</span> '+m.group(3),src)
    open(f'{BASE}/work/{k}.src.html','w').write(src)
    subprocess.check_call(['python3',f'{BASE}/tools/mark.py',f'{BASE}/work/{k}.src.html',f'{BASE}/work/{k}.html',f'{BASE}/work/{k}.json',k])
