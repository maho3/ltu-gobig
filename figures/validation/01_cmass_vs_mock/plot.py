"""2x4 grid: face-on (top) and edge-on (bottom) slices for observed/simulated NGC and SGC."""
import matplotlib.pyplot as plt

from gobig import io, style, palette, labels

PAPER, FIG, NAME = 'validation', '01_cmass_vs_mock', 'cmass_comparison_comoving'
AXLIM = (1900, 1400, 1000)  # half-widths in x, y, z [Mpc/h]


def _panel(ax_face, ax_edge, d, color, title):
    ax_face.plot(*d['face_xy'].T, ',', c=color, rasterized=True)
    for seg in d['hull_xy']:
        ax_face.plot(seg[:, 0], seg[:, 1], c='gray', lw=0.6)
    ax_face.set_xlim(-AXLIM[0], AXLIM[0])
    ax_face.set_ylim(-AXLIM[1], AXLIM[1])
    ax_face.set_title(title, pad=3)

    ax_edge.plot(*d['edge_xz'].T, ',', c=color, rasterized=True)
    for seg in d['hull_xz']:
        ax_edge.plot(seg[:, 0], seg[:, 1], c='gray', lw=0.6)
    ax_edge.set_ylim(-AXLIM[2], AXLIM[2])
    ax_edge.set_xlabel(r'$x$ ' + labels.UNITS['Mpch'])
    for ax in (ax_face, ax_edge):
        ax.set_aspect('equal')


def make(cmass_only=False):
    style.setup()
    cols = [('cmass_ngc', 'cmass', 'Observed NGC'), ('mock_ngc', 'ltu', 'Simulated NGC'),
            ('cmass_sgc', 'cmass', 'Observed SGC'), ('mock_sgc', 'ltu', 'Simulated SGC')]
    if cmass_only:
        cols = [c for c in cols if c[0].startswith('cmass')]
    data = {name: io.load_product(PAPER, FIG, name) for name, _, _ in cols}

    n = len(cols)
    fig, axs = plt.subplots(
        2, n, figsize=style.figsize('text', aspect=0.33 if n == 4 else 0.62),
        sharex=True, gridspec_kw=dict(height_ratios=[AXLIM[1], AXLIM[2]], hspace=0.04, wspace=0.06))
    for j, (name, key, title) in enumerate(cols):
        _panel(axs[0, j], axs[1, j], data[name], palette.color(key), title)
        if j > 0:
            axs[0, j].tick_params(labelleft=False)
            axs[1, j].tick_params(labelleft=False)
    axs[0, 0].set_ylabel(r'$y$ ' + labels.UNITS['Mpch'])
    axs[1, 0].set_ylabel(r'$z$ ' + labels.UNITS['Mpch'])
    fig.align_ylabels(axs[:, 0])

    style.save(fig, PAPER, NAME, dpi=400)
    return fig


if __name__ == '__main__':
    import sys
    make(cmass_only='--cmass-only' in sys.argv)
