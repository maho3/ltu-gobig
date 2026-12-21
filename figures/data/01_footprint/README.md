Status: ready (Mollweide footprint + n(z)); caption in 2_observation.tex still to be updated

# CMASS NGC and SGC footprints and redshift distributions (Data paper, Fig. 1)

Replaces the `template_ngc.png` / `template_sgc.png` placeholders in
`LtU_GoBig_Data/2_observation.tex` (`fig:observables`). Left: the NGC and SGC footprints
in a Mollweide projection centred on RA=100 deg (occupied 0.25 deg cells of the galaxy catalog). Right:
the redshift distributions n(z) of both caps for 0.4 < z < 0.7.

Inputs (read-only): `$CMASS_WDIR/obs/galaxy_DR12v5_CMASS_{North,South}.fits`.
Products: `sky.npz` (2D histograms), `nz.npz`. `prepare.py` runs in ~1 min on a login node.

Output: `LtU_GoBig_Data/figures/cmass_footprint.pdf`.

TODO: decide whether to overlay the SIMBIG / redshift-slice cuts used in Figs 2-3 of the Data paper.
