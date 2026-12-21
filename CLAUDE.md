# ltu-gobig — instructions for Claude sessions

This repo generates the figures and tables of the three LtU-GoBig papers from saved intermediate
products. README.md has the layout, env vars and setup; FIGURES.md is the living figure list.
Sibling repos: `../ltu-cmass` (pipeline; its CLAUDE.md documents the data layout under
`$CMASS_WDIR` and the model-tree conventions) and `../ltu-gobig-notes` (experiment write-ups and
the ad-hoc analysis scripts many figures descend from).

## Working protocol

- Work on **one figure, or a batch the user names, per request**. Never pre-create directories for
  figures that are not being worked on.
- Start by reading the figure's row in FIGURES.md and its `README.md` (if the dir exists). Then check
  what exists on Delta under `$CMASS_WDIR` (suites, `diag/` summaries, `models/<tracer>/<summary>/<kcut>/`)
  versus what the figure needs. Report the gap plainly.
- When something must be generated or moved (train a network, run `cmass.*` pipeline stages,
  Globus transfers from Bridges/Anvil, collaborator code), **give the user the exact commands and
  stop**. Do not write or submit those jobs; the user runs them. `jobs/prepare.sbatch` is the only
  job script here and it only runs a figure's `prepare.py`.
- Once inputs exist: write `prepare.py` (products via `gobig.io.save_product`), `plot.py`
  (`make()` using `gobig.style.setup()`, `gobig.style.figsize()`, `gobig.palette`, `gobig.labels`,
  saved via `gobig.style.save`), optional `table.py`; run them; look at the PNG in `previews/`;
  update the figure README's `Status:` line and the FIGURES.md row.

## Hard rules

- `$CMASS_WDIR` is **read-only**. Writes go only to `$GOBIG_FIGDATA`, `previews/`, and the latex
  repos' `figures/` and `tables/`. `gobig.paths.assert_writable` enforces this; do not bypass it.
- Latex repos: write the PDF/`.tex` and leave it **uncommitted** there. Never commit in
  `/u/maho3/latex/ltu/*`.
- Branches: `matt` is the working branch for all edits; the user squash-merges it into `main`
  periodically. Do not create other branches unless asked.
- Commits here: plain messages, **no Claude co-author trailer**, no push unless asked. Ask before
  pushing.
- Figure files are named by content (`cmass_footprint.pdf`), never by figure number; numbers shift.
- Every product gets a provenance sidecar (automatic through `save_product`); keep `inputs=` honest.
- Fixed RNG seeds for any posterior subsampling in `plot.py`.
- Keep FIGURES.md current when figures are added, removed, renumbered or change status.

## Style

ApJ two-column (aastex631): `COLUMN = 3.35 in`, `TEXT = 7.1 in`, 8 pt STIX serif, Okabe-Ito palette
with one fixed color per data source (`gobig.palette.SUITE`: cmass, ltu, quijote, quijote_fof, abacus,
mtng, ...). Vector PDF; rasterize only dense point clouds (`rasterized=True`).
