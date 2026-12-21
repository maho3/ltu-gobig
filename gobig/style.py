"""ApJ figure sizing and style. Call setup() once at the top of every plot.py."""
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt

from . import paths

COLUMN = 3.35   # inches, aastex631 \columnwidth
TEXT = 7.10     # inches, aastex631 \textwidth
GOLDEN = 0.618

_STYLE = Path(__file__).with_name('apj.mplstyle')


def setup():
    plt.style.use(str(_STYLE))


def figsize(width='column', aspect=GOLDEN, nrows=1, ncols=1, panel_aspect=None):
    """Figure size in inches.

    width: 'column', 'text', or a float in inches.
    aspect: height/width of the whole figure (ignored if panel_aspect given).
    panel_aspect: height/width of one panel; total height follows nrows/ncols.
    """
    w = {'column': COLUMN, 'text': TEXT}.get(width, width)
    if panel_aspect is not None:
        h = w / ncols * panel_aspect * nrows
    else:
        h = w * aspect
    return (w, h)


def save(fig, paper, name, preview=True, **kw):
    """Save fig as PDF into the paper's latex figures/ dir and (optionally) a PNG
    preview under <repo>/previews/. Returns the PDF path."""
    pdf = paths.assert_writable(paths.figure_out(paper, name))
    pdf.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(pdf, **kw)
    if preview:
        png = paths.assert_writable(paths.preview_out(paper, name))
        kw.pop('dpi', None)
        fig.savefig(png, dpi=150, **kw)
    return pdf


def hide_inner_labels(axs):
    """For a 2D grid of sharex/sharey axes, drop tick labels on inner panels."""
    import numpy as np
    axs = np.atleast_2d(axs)
    for i in range(axs.shape[0]):
        for j in range(axs.shape[1]):
            if j > 0:
                axs[i, j].tick_params(labelleft=False)
            if i < axs.shape[0] - 1:
                axs[i, j].tick_params(labelbottom=False)


def panel_label(ax, text, loc='upper left', **kw):
    """Small corner annotation like '(a)'."""
    x, ha = (0.03, 'left') if 'left' in loc else (0.97, 'right')
    y, va = (0.95, 'top') if 'upper' in loc else (0.05, 'bottom')
    ax.text(x, y, text, transform=ax.transAxes, ha=ha, va=va, **kw)
