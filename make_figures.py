#!/usr/bin/env python
"""Regenerate paper figures from saved intermediate products.

    python make_figures.py --list
    python make_figures.py data                      # all figures of paper 3
    python make_figures.py data --only 01_footprint  # one figure
    python make_figures.py validation --prepare --only 01_cmass_vs_mock -- --lhid 663

Figures are discovered from figures/<paper>/<dir>/plot.py. Each plot.py defines
make() -> matplotlib Figure (saved via gobig.style.save) or performs its own
save and returns None. Each prepare.py defines main(argv).
"""
import argparse
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from gobig import paths  # noqa: E402


def discover(paper=None):
    figs = []
    for pdir in sorted((ROOT / 'figures').iterdir()):
        if not pdir.is_dir() or (paper and pdir.name != paper):
            continue
        for fdir in sorted(pdir.iterdir()):
            if fdir.is_dir() and not fdir.name.startswith(('_', '.')):
                figs.append((pdir.name, fdir))
    return figs


def status_line(fdir):
    readme = fdir / 'README.md'
    if not readme.exists():
        return 'no README'
    for line in readme.read_text().splitlines():
        if line.lower().startswith('status:'):
            return line.split(':', 1)[1].strip()
    return '?'


def load_module(path):
    spec = importlib.util.spec_from_file_location(path.stem + '_' + path.parent.name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(path.parent))
    spec.loader.exec_module(mod)
    sys.path.pop(0)
    return mod


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('paper', nargs='?', choices=list(paths.PAPERS))
    ap.add_argument('--only', action='append', help='figure dir name(s) to run')
    ap.add_argument('--prepare', action='store_true', help='run prepare.py instead of plot.py')
    ap.add_argument('--list', action='store_true')
    ap.add_argument('rest', nargs=argparse.REMAINDER, help='args after -- go to prepare.py')
    a = ap.parse_args()

    figs = discover(a.paper)
    if a.only:
        figs = [f for f in figs if f[1].name in a.only]
    if a.list or not figs:
        for paper, fdir in discover(a.paper):
            has = ''.join(c for c, s in [('P', 'prepare.py'), ('p', 'plot.py'), ('t', 'table.py')]
                          if (fdir / s).exists())
            print(f'{paper:15s} {fdir.name:35s} [{has:3s}] {status_line(fdir)}')
        if not figs and not a.list:
            print('nothing matched', file=sys.stderr)
        return

    rest = a.rest[1:] if a.rest[:1] == ['--'] else a.rest
    failures = 0
    for paper, fdir in figs:
        script = fdir / ('prepare.py' if a.prepare else 'plot.py')
        if not script.exists():
            print(f'-- {paper}/{fdir.name}: no {script.name}, skipping')
            continue
        print(f'== {paper}/{fdir.name}: {script.name}')
        try:
            mod = load_module(script)
            if a.prepare:
                mod.main(rest)
            else:
                mod.make()
                tbl = fdir / 'table.py'
                if tbl.exists():
                    load_module(tbl).make()
        except Exception as e:  # keep going, report at the end
            failures += 1
            print(f'   FAILED: {type(e).__name__}: {e}', file=sys.stderr)
    sys.exit(1 if failures else 0)


if __name__ == '__main__':
    main()
