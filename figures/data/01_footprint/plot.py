"""CMASS NGC/SGC footprints in a Mollweide projection (left) and n(z) (right)."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

from gobig import io, style, palette

PAPER, FIG, NAME = 'data', '01_footprint', 'cmass_footprint'

# BOSS DR12 CMASS effective areas [deg^2] (Reid et al. 2016), to turn n(z) counts into densities
AREA_DEG2 = {'ngc': 6851., 'sgc': 2525.}
COLORS = {'ngc': palette.color('ltu'), 'sgc': palette.color('quijote')}
RA_CENTER = 100.  # RA at the map centre, chosen so neither cap crosses the edge


def _mollweide_cap(ax, ra_e, dec_e, counts, color, min_count=1):
    """Fill the occupied (RA, Dec) cells of one cap in a Mollweide axes.

    RA is mapped to longitude in [-180, 180) with RA increasing to the left
    (astronomical convention), i.e. lon = -(RA - RA_CENTER)."""
    occ = counts >= min_count
    cmap = ListedColormap([(0, 0, 0, 0), color])
    ra_w = ((ra_e - RA_CENTER + 180) % 360) - 180   # RA relative to centre, wrapped to [-180, 180)
    ra_lon = -np.deg2rad(ra_w)                       # longitude, RA increasing to the left
    dec_lat = np.deg2rad(dec_e)
    # pcolormesh needs monotone x; split the mesh at the wrap and draw each piece
    wrap = np.where(np.diff(ra_lon) > 0)[0]    # lon decreases with RA; a jump up marks the wrap
    for idx in np.split(np.arange(len(ra_e)), wrap + 1):
        if len(idx) < 2:
            continue
        ax.pcolormesh(ra_lon[idx[0]:idx[-1] + 1], dec_lat, occ[idx[0]:idx[-1]].T.astype(float),
                      cmap=cmap, vmin=0, vmax=1, shading='flat', rasterized=True, zorder=0)


def make():
    style.setup()
    sky = io.load_product(PAPER, FIG, 'sky')
    nz = io.load_product(PAPER, FIG, 'nz')

    fig = plt.figure(figsize=style.figsize('text', aspect=0.36))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.9, 1], wspace=0.25,
                          left=0.03, right=0.99, top=0.96, bottom=0.14)
    ax_sky = fig.add_subplot(gs[0], projection='mollweide')
    ax_nz = fig.add_subplot(gs[1])

    ra_e, dec_e = sky['ra_edges'], sky['dec_edges']
    for cap in ['ngc', 'sgc']:
        _mollweide_cap(ax_sky, ra_e, dec_e, sky[cap], COLORS[cap])
    ax_sky.grid(True, lw=0.3, color='0.6', zorder=1)
    tick_ra = np.array([-120, -60, 0, 60, 120])   # longitudes
    ax_sky.set_xticks(np.deg2rad(tick_ra))
    ax_sky.set_xticklabels([rf'${int((RA_CENTER - t) % 360)}^\circ$' for t in tick_ra],
                           fontsize=6, color='0.2', zorder=3)
    ax_sky.set_yticks(np.deg2rad([-60, -30, 0, 30, 60]))
    ax_sky.set_yticklabels([r'$-60^\circ$', r'$-30^\circ$', r'$0^\circ$', r'$30^\circ$', r'$60^\circ$'],
                           fontsize=6, color='0.3')
    ax_sky.tick_params(length=0)
    ax_sky.text(np.deg2rad(RA_CENTER - 186), np.deg2rad(-12), f"CMASS NGC\n$N={int(sky['n_ngc']):,}$",
                ha='center', va='top', color=COLORS['ngc'])
    ax_sky.text(np.deg2rad(RA_CENTER - 0), np.deg2rad(-17), f"CMASS SGC\n$N={int(sky['n_sgc']):,}$",
                ha='center', va='top', color=COLORS['sgc'])
    ax_sky.set_xlabel('RA', labelpad=2)
    ax_sky.set_ylabel('Dec', labelpad=0)

    # n(z) as a comoving number density per cap
    z_e = nz['z_edges']
    zc = 0.5 * (z_e[1:] + z_e[:-1])
    dz = z_e[1] - z_e[0]
    for cap, label in [('ngc', 'NGC'), ('sgc', 'SGC')]:
        omega = AREA_DEG2[cap] * (np.pi / 180) ** 2
        n = nz[cap] / (nz['dV_dz_dOmega'] * dz * omega)
        ax_nz.step(zc, 1e4 * n, where='mid', color=COLORS[cap], label=label)
    ax_nz.set_xlabel(r'$z$')
    ax_nz.set_ylabel(r'$\bar{n}(z)\ [10^{-4}\,h^3\,{\rm Mpc}^{-3}]$')
    ax_nz.set_xlim(z_e[0], z_e[-1])
    ax_nz.set_ylim(0, None)
    ax_nz.legend(loc='upper right')

    style.save(fig, PAPER, NAME)
    return fig


if __name__ == '__main__':
    make()
