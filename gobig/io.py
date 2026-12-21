"""Loaders for raw inputs (read-only) and intermediate products (read/write)."""
from pathlib import Path
import numpy as np

from . import paths, provenance


class ProductMissing(FileNotFoundError):
    pass


# ── intermediate products ─────────────────────────────────────────────────────

def save_product(paper, fig, name, inputs=(), args=None, notes=None, **arrays):
    """Save arrays to <FIGDATA>/<paper>/<fig>/<name>.npz with a provenance sidecar."""
    out = paths.assert_writable(paths.figdata(paper, fig) / f'{name}.npz')
    np.savez(out, **arrays)
    provenance.record(out, inputs=inputs, args=args, notes=notes)
    return out


def load_product(paper, fig, name):
    """Load a product; raise ProductMissing with the prepare command if absent."""
    p = paths.figdata(paper, fig, mkdir=False) / f'{name}.npz'
    if not p.exists():
        raise ProductMissing(
            f'{p} not found. Generate it with:\n'
            f'  python figures/{paper}/{fig}/prepare.py   (or sbatch jobs/prepare.sbatch figures/{paper}/{fig})')
    return dict(np.load(p, allow_pickle=True))


# ── BOSS CMASS ────────────────────────────────────────────────────────────────

CMASS_FIELDS = ['RA', 'DEC', 'Z', 'WEIGHT_SYSTOT', 'WEIGHT_NOZ', 'WEIGHT_CP', 'WEIGHT_FKP']


def cmass_path(cap):
    cap = {'ngc': 'North', 'sgc': 'South'}[cap.lower()]
    return paths.CMASS_WDIR / 'obs' / f'galaxy_DR12v5_CMASS_{cap}.fits'


def load_cmass(cap, zlim=(0.4, 0.7), fields=CMASS_FIELDS):
    """BOSS DR12 CMASS galaxy catalog as a DataFrame, cut to zlim."""
    import pandas as pd
    from astropy.io import fits
    with fits.open(cmass_path(cap)) as hdul:
        d = hdul[1].data
        df = pd.DataFrame({f: np.asarray(d[f], dtype=float) for f in fields})
    if zlim is not None:
        df = df[(df.Z > zlim[0]) & (df.Z < zlim[1])].reset_index(drop=True)
    return df


# ── simulation outputs ────────────────────────────────────────────────────────

def load_lightcone(path, keys=('ra', 'dec', 'z')):
    """Lightcone catalog h5 -> dict of arrays (ra, dec, z, + optional galsnap etc.)."""
    import h5py
    out = {}
    with h5py.File(path, 'r') as f:
        for k in keys:
            if k in f:
                out[k] = f[k][...]
    return out


def lightcone_path(suite, sim, L, N, lhid, geometry, hod_seed, aug_seed=0):
    """<source>/<geometry>_lightcone/hod{seed:05d}_aug{aug:05d}.h5"""
    return (paths.source_path(suite, sim, L, N, lhid) / f'{geometry}_lightcone'
            / f'hod{hod_seed:05d}_aug{aug_seed:05d}.h5')


def load_cosmo(lhid, cosmofile='params/latin_hypercube_params.txt'):
    """[Omega_m, Omega_b, h, n_s, sigma_8] for an lhid. 'fid' -> Quijote fiducial."""
    from .labels import FIDUCIAL, COSMO
    if lhid == 'fid':
        return np.array([FIDUCIAL[c] for c in COSMO])
    table = np.loadtxt(paths.LTU_CMASS / cosmofile)
    return table[int(lhid)]


def closest_lhid(target, cosmofile='params/latin_hypercube_params.txt', exclude_exact=True):
    """lhid whose cosmology is nearest `target` in prior-std-normalised units.

    exclude_exact drops rows identical to target (e.g. lhid 2000 is the Quijote
    fiducial itself in latin_hypercube_params.txt)."""
    table = np.loadtxt(paths.LTU_CMASS / cosmofile)
    d = np.linalg.norm((table - np.asarray(target)) / table.std(axis=0), axis=1)
    if exclude_exact:
        d[d == 0] = np.inf
    return int(np.argmin(d))


# ── trained models ────────────────────────────────────────────────────────────

def load_model_test(model_dir):
    """theta_test, x_test, ids_test, posterior_samples from a model dir.

    samples has shape (n_draws, n_test, n_params)."""
    model_dir = Path(model_dir)
    out = {}
    for k in ['theta_test', 'x_test', 'ids_test', 'nbar_test', 'posterior_samples']:
        p = model_dir / f'{k}.npy'
        if p.exists():
            out[k] = np.load(p)
    return out
