"""Path resolution for data roots and outputs.

Environment variables (Delta defaults in parentheses):
  CMASS_WDIR     root of the simulation/inference data   (/work/hdd/bdne/maho3/cmass-ili)
  GOBIG_FIGDATA  intermediate figure products            ($CMASS_WDIR/paper_figdata)
  GOBIG_LATEX    parent dir of the three latex repos     (/u/maho3/latex/ltu)
  LTU_CMASS      checkout of ltu-cmass (namespace pkg)   (/u/maho3/git/ltu-cmass)

Writes are only allowed under GOBIG_FIGDATA, <repo>/previews, and the latex
repos' figures/ and tables/ directories. Everything under CMASS_WDIR is read-only.
"""
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

CMASS_WDIR = Path(os.environ.get('CMASS_WDIR', '/work/hdd/bdne/maho3/cmass-ili'))
FIGDATA = Path(os.environ.get('GOBIG_FIGDATA', CMASS_WDIR / 'paper_figdata'))
LATEX_ROOT = Path(os.environ.get('GOBIG_LATEX', '/u/maho3/latex/ltu'))
LTU_CMASS = Path(os.environ.get('LTU_CMASS', '/u/maho3/git/ltu-gobig/../ltu-cmass')).resolve()
PREVIEWS = REPO_ROOT / 'previews'

# paper key (figures/<paper>/) -> latex repo directory name
PAPERS = {
    'validation': 'LtU_GoBig_Validation',
    'mock_inference': 'LtU_GoBig_Mock_Inference',
    'data': 'LtU_GoBig_Data',
}


def ensure_cmass_importable():
    """`cmass` in ltu-cmass is a namespace package (no __init__.py), so pip's
    `find:` installs nothing. Put the checkout on sys.path if needed."""
    try:
        import cmass  # noqa: F401
    except ImportError:
        if LTU_CMASS.is_dir():
            sys.path.insert(0, str(LTU_CMASS))
        else:
            raise ImportError(f'ltu-cmass not found at {LTU_CMASS}; set LTU_CMASS')


def latex_dir(paper):
    return LATEX_ROOT / PAPERS[paper]


def figdata(paper, fig, mkdir=True):
    """Directory holding intermediate products for figures/<paper>/<fig>."""
    p = FIGDATA / paper / fig
    if mkdir:
        p.mkdir(parents=True, exist_ok=True)
    return p


def figure_out(paper, name, ext='pdf'):
    return latex_dir(paper) / 'figures' / f'{name}.{ext}'


def table_out(paper, name):
    return latex_dir(paper) / 'tables' / f'{name}.tex'


def preview_out(paper, name):
    PREVIEWS.mkdir(exist_ok=True)
    return PREVIEWS / f'{paper}__{name}.png'


def writable_roots():
    roots = [FIGDATA, PREVIEWS]
    for d in PAPERS.values():
        roots += [LATEX_ROOT / d / 'figures', LATEX_ROOT / d / 'tables']
    return roots


def assert_writable(path):
    """Guard: refuse to write anywhere except the sanctioned output roots."""
    path = Path(path).resolve()
    for root in writable_roots():
        try:
            path.relative_to(root.resolve())
            return path
        except ValueError:
            continue
    raise PermissionError(
        f'{path} is outside the allowed output roots '
        f'{[str(r) for r in writable_roots()]}')


def source_path(suite, sim, L, N, lhid):
    """Canonical per-lhid directory: <wdir>/<suite>/<sim>/L{L}-N{N}/<lhid>."""
    return CMASS_WDIR / suite / sim / f'L{L}-N{N}' / str(lhid)


def models_dir(suite, sim, tracer):
    """<wdir>/<suite>/<sim>/models/<tracer>"""
    return CMASS_WDIR / suite / sim / 'models' / tracer
