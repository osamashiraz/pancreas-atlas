#!/usr/bin/env python3
"""Checks that the PDA metastasis map (dist/figures/pda-metastasis-map.html) shows the organ shares recorded in
repo/data/msk-met-organ-shares.csv, and spot-checks the values quoted in docs (MSK-MET, Nguyen et al. Cell 2022).
  python3 viewer/test/map_check.py"""
import csv, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
html = (ROOT / 'dist' / 'figures' / 'pda-metastasis-map.html').read_text()
i = html.find('window.PZW = ') + len('window.PZW = ')
data = json.JSONDecoder().raw_decode(html[i:])[0]['data']
bad = [f'unexpected group {k}' for k in data if k not in ('PAAD', 'PanCan')]
for row in csv.DictReader(open(ROOT / 'repo' / 'data' / 'msk-met-organ-shares.csv')):
    for col, key in (('PAAD_pct', 'PAAD'), ('PanCan_pct', 'PanCan')):
        if str(data[key].get(row['site'], '')) != row[col]: bad.append(f"{key} {row['site']}: map {data[key].get(row['site'])} vs csv {row[col]}")
spot = {('PAAD', 'Liver'): 64, ('PAAD', 'Intra-Abd'): 42, ('PAAD', 'Biliary tract'): 29, ('PAAD', 'Bowel'): 27, ('PAAD', 'Lung'): 26,
        ('PAAD', 'Distant LN'): 14, ('PAAD', 'Bone'): 14, ('PAAD', 'Adrenal Gland'): 8, ('PanCan', 'Liver'): 41}
bad += [f'{k}: {data[k[0]][k[1]]} != {v}' for k, v in spot.items() if data[k[0]][k[1]] != v]
print(f"{len(data['PAAD'])} sites checked against the CSV and {len(spot)} spot values")
for b in bad: print('FAIL', b)
sys.exit(1 if bad else 0)
