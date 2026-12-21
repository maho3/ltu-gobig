"""Extract face-on / edge-on slices of CMASS and mock lightcones in rotated comoving coords."""
import argparse
from pathlib import Path
import numpy as np

from gobig import io, sky

PAPER, FIG = 'validation', '01_cmass_vs_mock'
ZLIM = (0.4, 0.7)
# face-on shell and edge-on declination strips (deg), per cap
DZ = (0.58, 0.60)
DDEC = {'ngc': (33., 35.), 'sgc': (0., 2.)}


def slices(rdz, cap):
    """Rotate to the footprint centre; keep the two slices and the hulls."""
    rdz = np.asarray(rdz, dtype=float)
    xyz = sky.rotate_to_middle(sky.rdz_to_xyz(rdz))
    face = (rdz[:, 2] > DZ[0]) & (rdz[:, 2] < DZ[1])
    edge = (rdz[:, 1] > DDEC[cap][0]) & (rdz[:, 1] < DDEC[cap][1])
    return dict(face_xy=xyz[face][:, :2], edge_xz=xyz[edge][:, [0, 2]],
                hull_xy=sky.convex_hull_segments(xyz[:, :2]),
                hull_xz=sky.convex_hull_segments(xyz[:, [0, 2]]),
                extent=np.ptp(xyz, axis=0), n=len(xyz))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cmass-only', action='store_true')
    ap.add_argument('--ngc-lightcone', type=Path, help='mock NGC lightcone h5')
    ap.add_argument('--sgc-lightcone', type=Path, help='mock SGC lightcone h5')
    a = ap.parse_args(argv)

    for cap in ['ngc', 'sgc']:
        df = io.load_cmass(cap, zlim=ZLIM, fields=['RA', 'DEC', 'Z'])
        out = slices(df[['RA', 'DEC', 'Z']].values, cap)
        print(f'cmass {cap}: {out["n"]} galaxies, extent {out["extent"].round()} Mpc/h')
        io.save_product(PAPER, FIG, f'cmass_{cap}', inputs=[io.cmass_path(cap)], args=a, **out)

    if a.cmass_only:
        return
    for cap, path in [('ngc', a.ngc_lightcone), ('sgc', a.sgc_lightcone)]:
        if path is None:
            raise SystemExit(f'--{cap}-lightcone is required unless --cmass-only')
        lc = io.load_lightcone(path)
        rdz = np.stack([lc['ra'], lc['dec'], lc['z']], axis=1)
        rdz = rdz[(rdz[:, 2] > ZLIM[0]) & (rdz[:, 2] < ZLIM[1])]
        out = slices(rdz, cap)
        print(f'mock {cap}: {out["n"]} galaxies, extent {out["extent"].round()} Mpc/h')
        io.save_product(PAPER, FIG, f'mock_{cap}', inputs=[path], args=a, **out)


if __name__ == '__main__':
    main()
