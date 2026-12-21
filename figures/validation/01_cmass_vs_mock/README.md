Status: CMASS panels work; mock lightcone panels need a charm7 NGC and SGC lightcone (none on Delta); prior-sample panels not started

# Observed vs simulated CMASS lightcone slices (Validation paper, Fig. 1)

Face-on (thin redshift shell) and edge-on (thin declination strip) slices of the
BOSS CMASS NGC and SGC next to one FastPM+CHARM mock at a near-fiducial cosmology,
with the convex hull of each full footprint. Ported from the old
`paper/framework/fig1_footprint.ipynb` (recoverable via `git show 222323f:paper/framework/fig1_footprint.ipynb`).

Planned additions (not yet implemented): panels of prior samples of n(z), P_l(k)
and B(k) compared with CMASS, with the plotted cosmology highlighted.

Inputs (read-only):
- `$CMASS_WDIR/obs/galaxy_DR12v5_CMASS_{North,South}.fits`
- an NGC lightcone from a 3 Gpc/h mock (`mtnglike/<sim>/L3000-N384/<lhid>/ngc_lightcone/hod*_aug*.h5`)
- an SGC lightcone from a 2 Gpc/h mock (`abacuslike/<sim>/L2000-N256/<lhid>/sgc_lightcone/hod*_aug*.h5`)
  The old figure used lhid 663 (cosmology 0.3223, 0.04625, 0.7015, 0.9607, 0.8311), hod seed 6632.
  As of 2026-12-21 no `*_lightcone` catalogs exist on Delta (galaxy dirs were removed after
  diagnostics); they must be regenerated with `cmass.survey.lightcone` for the chosen lhid.
  The same lhid must be used for Validation Fig. 6 (lightcone construction).

Products: `cmass_<cap>.npz`, `mock_<cap>.npz` holding rotated comoving positions of the
two slices plus hull segments (a few MB each).

Usage:
    python figures/validation/01_cmass_vs_mock/prepare.py --cmass-only
    python figures/validation/01_cmass_vs_mock/prepare.py --ngc-lightcone <path> --sgc-lightcone <path>

Output: `LtU_GoBig_Validation/figures/cmass_comparison_comoving.pdf`.
