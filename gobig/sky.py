"""Sky <-> comoving geometry helpers (wrapping cmass.survey.tools)."""
import numpy as np
from astropy.cosmology import Planck18

from . import paths

paths.ensure_cmass_importable()
from cmass.survey.tools import sky_to_xyz, xyz_to_sky, rotate_to_z  # noqa: E402

DEFAULT_COSMO = Planck18


def rdz_to_xyz(rdz, cosmo=DEFAULT_COSMO):
    return sky_to_xyz(np.asarray(rdz, dtype=float), cosmo)


def rotate_to_middle(xyz, cosmo=DEFAULT_COSMO):
    """Translate a footprint so its mean sits at the origin and rotate so the
    line of sight to that mean points along +z."""
    mean_xyz = np.mean(xyz, axis=0)
    med_rdz = xyz_to_sky(mean_xyz, cosmo=cosmo)[0]
    med_xyz = sky_to_xyz(med_rdz, cosmo)
    rot, _ = rotate_to_z(med_xyz, cosmo)
    return rot.apply(xyz - med_xyz)


def convex_hull_segments(xy):
    """Line segments of the 2D convex hull, as an (n, 2, 2) array."""
    from scipy.spatial import ConvexHull
    hull = ConvexHull(xy)
    return np.array([xy[s] for s in hull.simplices])


def plot_convex_hull(xy, ax, **kw):
    for seg in convex_hull_segments(xy):
        ax.plot(seg[:, 0], seg[:, 1], **kw)
