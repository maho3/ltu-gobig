# ltu-gobig

Figure and table generation for the three LtU-GoBig CMASS papers:

| key | paper | latex repo |
|---|---|---|
| `validation` | Paper 1: Validation of the LtU-CMASS forward model | `/u/maho3/latex/ltu/LtU_GoBig_Validation` |
| `mock_inference` | Paper 2: Mock inference | `/u/maho3/latex/ltu/LtU_GoBig_Mock_Inference` |
| `data` | Paper 3: CMASS data constraints | `/u/maho3/latex/ltu/LtU_GoBig_Data` |

Simulation and inference code: <https://github.com/maho3/ltu-cmass> (`../ltu-cmass`).
Experiment logs: `../ltu-gobig-notes`. The living figure list with status is [FIGURES.md](FIGURES.md).

## Layout

```
gobig/                shared library: paths, ApJ style, palette, labels, loaders, posteriors, tables
figures/<paper>/<NN_name>/
    prepare.py        heavy step: reads $CMASS_WDIR (read-only), writes products to $GOBIG_FIGDATA
    plot.py           fast step: reads products, writes the PDF into the latex repo + a PNG preview
    table.py          optional: writes a .tex table into the latex repo
    README.md         first line "Status: ..."; what the figure shows, inputs, products, TODOs
make_figures.py       CLI to list / plot / prepare figures
jobs/prepare.sbatch   generic SLURM wrapper for prepare.py on Delta
scripts/              one-off preprocessing of external simulations (Quijote, Abacus, MTNG)
data -> $GOBIG_FIGDATA  symlink (gitignored);  previews/  PNGs (gitignored)
```

Data roots (override with env vars):

| var | default | meaning |
|---|---|---|
| `CMASS_WDIR` | `/work/hdd/bdne/maho3/cmass-ili` | simulations, summaries, trained models (**read-only**) |
| `GOBIG_FIGDATA` | `$CMASS_WDIR/paper_figdata` | intermediate products, one dir per figure, with `.json` provenance sidecars |
| `GOBIG_LATEX` | `/u/maho3/latex/ltu` | parent of the three latex repos; PDFs go to `<repo>/figures/`, tables to `<repo>/tables/` |
| `LTU_CMASS` | `../ltu-cmass` | ltu-cmass checkout |

Figure PDFs written into the latex repos are left uncommitted there and copied to Overleaf by hand.

## Setup

```bash
conda activate cmass
pip install getdist
pip install -e .
# `cmass` is a namespace package (no __init__.py) so `pip install -e ../ltu-cmass` installs nothing;
# instead put the checkout on the path once:
echo /u/maho3/git/ltu-cmass > $(python -c "import site; print(site.getsitepackages()[0])")/ltu_cmass.pth
```

## Usage

```bash
python make_figures.py --list                                  # all figure dirs and their status
python make_figures.py data --only 01_footprint --prepare      # build products (or: sbatch jobs/prepare.sbatch figures/data/01_footprint)
python make_figures.py data --only 01_footprint                # render PDF + preview
python make_figures.py validation                              # every figure of one paper
```

Arguments after `--` are forwarded to `prepare.py`. A `plot.py` whose products are missing fails
with the `prepare.py` command to run.

## Old notebooks

The 2025 inference/diagnostic notebooks (`experiments/`, `paper/`, `tests/`) were removed in the
December 2026 restructure; their write-ups live in `../ltu-gobig-notes`. To look at them again:

```bash
git log --oneline -- experiments paper tests             # history
git show a62a01e:paper/framework/fig1_footprint.ipynb > /tmp/fig1.ipynb   # one file
git checkout a62a01e -- experiments/                     # whole directory into the working tree
```

`a62a01e` is the last commit that contains them.
