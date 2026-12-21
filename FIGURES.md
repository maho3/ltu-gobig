# Figure list

Living list of every paper figure, its script directory under `figures/<paper>/`, and what it needs.
Update this file whenever a figure is added, removed, renumbered or changes status.

Tags: **new** = needs to be made, **remake** = exists but needs changes, **done** = already in place.
Status: *not started* (no directory yet), *in progress*, *ready* (PDF regenerates from products).

Data notes are as of 2026-12-21, from `ltu-cmass/data_accounting/manifest.tsv` and the Delta disk
(`$CMASS_WDIR`). "Bridges only" means a Globus transfer is needed first. Charm7 is the current CHARM
generation; its suites on Delta are `quijotelike/fastpm_charm7_*`, `abacuslike/fastpm_charm7_*`,
`mtnglike/fastpm_charm7`. Test suites with models on Delta: `quijote/nbody_comp_gridnoise`,
`abacus/nbody_comp_gridnoise[_reparam]`, `quijote3gpch/nbody`, `mtng/nbody`. No `*_lightcone`
galaxy catalogs survive on Delta (removed after diagnostics); lightcone figures need regeneration.

## Paper 1: Validation (`figures/validation/`, latex `LtU_GoBig_Validation`)

| # | dir | tag | status | notes / data |
|---|-----|-----|--------|--------------|
| 1 | `01_cmass_vs_mock` | remake | in progress | Face-on and edge-on CMASS slices vs one charm7 mock at a near-fiducial cosmology. CMASS panels work. Mock panels need an NGC (3 Gpc/h, mtnglike) and SGC (2 Gpc/h, abacuslike) lightcone regenerated with the final pipeline; old figure used lhid 663. Still to add: prior-sample panels of n(z), P_l(k), B(k) vs CMASS with the plotted cosmology highlighted. Same lhid as Fig. 6. |
| 2 | – | done | ready | Pipeline schematic `ltucmass_diagram.pdf`, drawn by hand. |
| 3 | `03_halo_model_performance` | new | not started | CHARM vs Quijote with matched ICs: HMF, P(k), B(k), c(M). Quijote Rockstar `quijote/nbody` and CHARM `quijotelike/fastpm_charm7*` on Delta. Measurement code to be pulled from collaborators; similar plots in notes `2026-07-08_sanity_quijote_charm_1and2gpch`. |
| 4 | `04_hod_coverage` | new | not started | Do HOD mock galaxy P(k) cover the MTNG SAM galaxy P(k)? MTNG SAM summaries location TBD (`mtng/nbody` on Delta holds the halo lightcone). Collaborator code TODO. |
| 5 | `05_pqmass` | remake | not started | PQMass chi2 histograms for density, halos, HOD galaxies (RSD). Drop Pinocchio; add Quijote FoF. PQMass samples are an external input (collaborator). Quijote FoF halos Bridges only. |
| 6 | `06_lightcone_construction` | remake | not started | Galaxies colored by source-snapshot scale factor + per-snapshot n(z). Use the lhid of Fig. 1; needs the multisnapshot lightcone with `galsnap` saved. |
| 7 | – | done | ready | Fiber collision before/after, `fiber_collision_plot_shrink.pdf`. |
| 8 | `08_pk_vs_noise` | remake | not started | Ratio mock/Quijote P(k) vs positional noise; split sigma_rad / sigma_tran, add P2 and squeezed B, show cosmology variance (1P set), pypower backend. `quijote/nbody_*gridnoise` on Delta; CHARM gridnoise counterpart and 1P set location TBD. |

## Paper 2: Mock Inference (`figures/mock_inference/`, latex `LtU_GoBig_Mock_Inference`)

| # | dir | tag | status | notes / data |
|---|-----|-----|--------|--------------|
| 1 | – | done | ready | Blinding/unblinding strategy diagram `unblinding.pdf`. |
| 2 | `02_selfconsistent_truepred` | new | not started | True vs predicted on the held-out test set, from `models/<tracer>/<summary>/<kcut>/{theta_test,posterior_samples}.npy` of the charm7 cosmoHOD suites (on Delta). Plot logic in notes `scripts/ood_noise_inference.py`. |
| 3 | `03_selfconsistent_coverage` | new | not started | PIT/SBC and TARP p-p plots; same inputs; `gobig.posteriors.{marginal_coverage,tarp_coverage}`. |
| 4 | `04_constraining_power` | new | not started | One panel per varied factor: number density, volume (1/2/3 Gpc/h ladder; notes `scripts/volume_scaling.py`), summary statistics. Number-density runs: check whether they exist. |
| 5 | `05_ensemble_agreement` | new | not started | Ensemble members / architectures on the same test posteriors; per-member `nets/net-*/posterior.pkl` exist in model dirs. |
| 6a | `06a_charm_vs_quijote_rockstar` | new | not started | Sets sigma and k cuts. `quijote/nbody_comp_gridnoise` models on Delta; notes `2026-07-29_ood_*`. |
| 6b | `06b_halofinder_robustness` | new | not started | Rockstar vs FoF, incl. sigma8 bias without velocity bias. Quijote FoF Bridges only; FoF test models not yet trained. |
| 6c | `06c_volume_scaling_3gpch` | new | not started | `quijote3gpch/nbody` on Delta with models; notes `2026-09-23_ood_mtnglike-fastpm_charm7_quijote3gpch-nbody`. |
| 6d | `06d_abacus` | new | not started | LtU HOD, AbacusHOD, mnu>0 and w!=-1 cosmologies. `abacus/nbody_comp_gridnoise[_reparam]` on Delta; AbacusHOD catalogs TBD. |
| 6e | `06e_mtng_lightcone` | new | not started | MTNG lightcone with SAM galaxies, sky footprint as inset. `mtng/nbody` models on Delta; notes `2026-09-23_ood_mtnglike-fastpm_charm7_mtng-nbody`. |
| 7 | `07_blinded_corner` | new | not started | Corner plot of the posterior on the blinded mock catalogs. Blinded catalogs location TBD. |
| 8 | `08_ppc` | new | not started | Posterior predictive check: resimulated n(z), P_l(k), B vs observed, for one Abacus sim, MTNG, and the blinded mock. `ltu-cmass/ppc/collect.py` machinery; Abacus PPC products in `$CMASS_WDIR/ppc/`. MTNG footprint can live here instead of 6e. |

## Paper 3: Data (`figures/data/`, latex `LtU_GoBig_Data`)

| # | dir | tag | status | notes / data |
|---|-----|-----|--------|--------------|
| 1 | `01_footprint` | remake | ready | NGC and SGC sky density + n(z) from `$CMASS_WDIR/obs/`. Output `cmass_footprint.pdf`; replaces `template_{ngc,sgc}.png` in `2_observation.tex`. Layout to be reviewed; may overlay the SIMBIG / z-slice cuts of Figs 2-3. |
| 2 | `02_sgc_vs_simbig` | new | not started | SGC posterior with SIMBIG cuts vs SIMBIG. SIMBIG chains in `literature/simbig` Bridges only; SGC/SIMBIG-cut inference not yet run. |
| 3 | `03_ngc_zslices` | new | not started | Constraints in thin NGC redshift slices. Inference runs TBD. |
| 4 | `04_full_corner` | remake | not started | getdist corner of cosmology + HOD, SGC and NGC. `real_data/cmass_ngc` on Delta; SGC TBD. |
| 5 | `05_om_s8` | remake | not started | Omega_m-sigma_8 from SGC and NGC, with/without Planck n_s prior, vs literature (Planck, BOSS, SIMBIG, Ivanov; `literature/processed/*.csv` Bridges only). |
| 6 | `06_posterior_resim` | new | not started | CMASS-like mocks drawn from the data posterior vs observed summaries; reuse the PPC machinery of Mock Inference Fig. 8. |

## Cross-figure dependencies

- Validation 1 and 6 use the same mock lhid / cosmology.
- Mock Inference 6e and 8 share the MTNG footprint panel (show it once).
- Data 1 and Validation 1 share `gobig.io.load_cmass`.
- Mock Inference 8 and Data 6 share the PPC pipeline.
