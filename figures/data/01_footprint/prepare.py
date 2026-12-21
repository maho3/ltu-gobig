"""Bin the CMASS NGC/SGC catalogs into sky-density maps and n(z) histograms."""
import argparse
import numpy as np
from astropy.cosmology import Planck18

from gobig import io

PAPER, FIG = 'data', '01_footprint'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dra', type=float, default=0.25, help='RA bin width [deg]')
    ap.add_argument('--ddec', type=float, default=0.25, help='Dec bin width [deg]')
    ap.add_argument('--dz', type=float, default=0.005, help='z bin width')
    ap.add_argument('--zlim', type=float, nargs=2, default=(0.4, 0.7))
    a = ap.parse_args(argv)

    ra_edges = np.arange(-60, 300 + a.dra, a.dra)  # SGC wraps through RA=0; shift to [-60, 300)
    dec_edges = np.arange(-15, 75 + a.ddec, a.ddec)
    z_edges = np.arange(a.zlim[0], a.zlim[1] + a.dz / 2, a.dz)

    sky, nz, counts, inputs = {}, {}, {}, []
    for cap in ['ngc', 'sgc']:
        df = io.load_cmass(cap, zlim=a.zlim)
        inputs.append(io.cmass_path(cap))
        ra = np.where(df.RA > 300, df.RA - 360, df.RA)
        w = df.WEIGHT_SYSTOT * (df.WEIGHT_NOZ + df.WEIGHT_CP - 1)
        sky[cap], _, _ = np.histogram2d(ra, df.DEC, bins=[ra_edges, dec_edges])
        nz[cap], _ = np.histogram(df.Z, bins=z_edges, weights=w)
        nz[cap + '_raw'], _ = np.histogram(df.Z, bins=z_edges)
        counts[cap] = len(df)
        print(f'{cap}: {len(df)} galaxies in {a.zlim}, RA [{ra.min():.1f}, {ra.max():.1f}], '
              f'Dec [{df.DEC.min():.1f}, {df.DEC.max():.1f}]')

    # comoving volume element per z bin for a unit sky area, for n(z) in h^3 Mpc^-3 / sr
    zc = 0.5 * (z_edges[1:] + z_edges[:-1])
    dV_dz_dOmega = Planck18.differential_comoving_volume(zc).value * Planck18.h**3  # (Mpc/h)^3 / sr

    io.save_product(PAPER, FIG, 'sky', inputs=inputs, args=a,
                    ra_edges=ra_edges, dec_edges=dec_edges, ngc=sky['ngc'], sgc=sky['sgc'],
                    n_ngc=counts['ngc'], n_sgc=counts['sgc'])
    io.save_product(PAPER, FIG, 'nz', inputs=inputs, args=a,
                    z_edges=z_edges, dV_dz_dOmega=dV_dz_dOmega, **nz)


if __name__ == '__main__':
    main()
