#!/usr/bin/env python3
"""Assemble the standalone zoom viewer (one self-contained HTML file) from its sources and the module's data.

  python3 viewer/build_viewer.py <path to the model folder, normally repo> [out.html]

Inputs:  viewer/template.html, viewer/src/app.js, and from the repo
         public/atlas-human/{tissue-block.json, tissue-block-head.json, tissue-block-tail.json, pancreas-region-male.glb,
         islets.manifest.json}, and data/human-pancreas-markers.json
Output:  dist/pancreas-organ-to-cell.html (about 8 MB; the published page must stay under 16 MB)

Each site shows its region's tested tissue block, built by repo/scripts/human/build_tissue_block.py.
"""
import base64, json, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    repo = Path(sys.argv[1]); atlas = repo / 'public' / 'atlas-human'
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent / 'dist' / 'pancreas-organ-to-cell.html'
    t = (HERE / 'template.html').read_text()
    esc = lambda s: s.strip().replace('</', '<\\/')
    islets = json.loads((atlas / 'islets.manifest.json').read_text())
    male = next(r for r in islets['references'] if r['sex'] == 'male')
    organ = {'densities': {k: v['densityPerMm3'] for k, v in male['regions'].items()}}
    parts = {
        '__APP_JS__': (HERE / 'src' / 'app.js').read_text(),
        '__BLOCK_BODY__': esc((atlas / 'tissue-block.json').read_text()),
        '__BLOCK_HEAD__': esc((atlas / 'tissue-block-head.json').read_text()),
        '__BLOCK_TAIL__': esc((atlas / 'tissue-block-tail.json').read_text()),
        '__ORGAN_JSON__': json.dumps(organ),
        '__REGION_GLB_B64__': base64.b64encode((atlas / 'pancreas-region-male.glb').read_bytes()).decode(),
        '__NEIGHBOURS_GLB_B64__': base64.b64encode((atlas / 'neighbours-male.glb').read_bytes()).decode(),
        '__HISTO_JSON__': json.dumps({p.stem: 'data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode() for p in sorted((HERE / 'assets' / 'histology').glob('*.jpg'))}),
        '__ATLAS_JSON__': esc(json.dumps(json.loads((HERE / 'src' / 'atlas.json').read_text()), ensure_ascii=False, separators=(',', ':'))),
        '__MARKERS_JSON__': esc((repo / 'data' / 'human-pancreas-markers.json').read_text()),
    }
    for k, v in parts.items():
        assert t.count(k) == 1, k
        t = t.replace(k, v)
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(t)
    # Atlas images are separate files beside the page (loaded only when the atlas is opened), not embedded.
    dst = out.parent / 'atlas'; dst.mkdir(exist_ok=True); src = HERE / 'assets' / 'atlas'
    for old in dst.glob('*.jpg'): old.unlink()
    for f in sorted(src.glob('*.jpg')): shutil.copyfile(f, dst / f.name)
    # Interactive process figures (standalone anima pages) copied beside the page; opened in an iframe on demand.
    figs_dst = out.parent / 'figures'; figs_dst.mkdir(exist_ok=True); figsrc = HERE.parent / 'figures'
    FIGS = {
        'pancreas-overview': 'pancreas-overview-anima/pancreas-overview-light.html',
        'pancreas-secretion': 'pancreas-secretion/pancreas-secretion-light.html',
        'acinar-cell': 'acinar-cell-anima/acinar-cell-light.html',
        'duct-duodenum-simple': 'duct-duodenum-simple-anima/duct-duodenum-simple-light.html',
        'islet-glucose-loop': 'islet-glucose-loop-anima/islet-glucose-loop-light.html',
        'beta-cell-steps': 'beta-cell-steps-anima/beta-cell-steps-light.html',
        'panin-pda-progression': 'PanIN-PDA progression model/panin-pda-progression.html',
        'kras-signaling-pda': 'kras-signaling-pda-anima/kras-signaling-pda.html',
        'pda-tumor-microenvironment': 'pda-tumor-microenvironment-anima/pda-tumor-microenvironment.html',
        'pda-metastasis-map': 'pda-metastasis-spread-figure/pda-metastasis-map.html',
        'pancreatitis-mechanism': 'pancreatitis-mechanism-anima/pancreatitis-mechanism.html',
    }
    WIDGETS = {'pda-metastasis-map'}
    # Figure sources are kept outside git; without them, keep the figures already in dist/ instead of deleting them.
    # Remove only retired figures (not in FIGS) and those about to be rewritten, so a partial figures/ folder keeps the rest.
    if any((figsrc / rel).exists() for rel in FIGS.values()):
        for old in figs_dst.glob('*.html'):
            if old.stem not in FIGS or (figsrc / FIGS[old.stem]).exists(): old.unlink()
    # When embedded in the app (viewer/src/figure-embed.html): hide the "Fig n" label, fold the caption and Sources into a
    # closed dropdown, fix doubled list numbers, name hovered parts beside the pointer, and cap the drawing's height.
    inject = (HERE / 'src' / 'figure-embed.html').read_text()
    for fid, rel in FIGS.items():
        srcf = figsrc / rel
        if srcf.exists():
            html = srcf.read_text()
            # Data widgets carry their own sources fold, theme and height messages; only anima figures get the wrapper.
            if fid not in WIDGETS: html = html.replace('</body>', inject + '</body>')
            (figs_dst / (fid + '.html')).write_text(html)
        else: print(f'  (process figure missing, skipped: {rel})')
    print(f'{out}: {len(t) / 1e6:.2f} MB')
    if len(t) > 16e6:
        raise SystemExit('Too large to publish as a single page (16 MB limit).')

if __name__ == '__main__':
    main()
