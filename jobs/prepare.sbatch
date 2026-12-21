#!/bin/bash
# Generic wrapper to run a figure's prepare.py on a Delta CPU node.
# Usage: sbatch jobs/prepare.sbatch figures/<paper>/<fig> [extra prepare.py args]
#SBATCH --job-name=gobig-prepare
#SBATCH --account=bdne-delta-cpu
#SBATCH --partition=cpu
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=04:00:00
#SBATCH --output=/work/hdd/bdne/maho3/jobout/gobig-prepare-%j.out

set -euo pipefail
source ~/.bashrc
conda activate cmass
cd /u/maho3/git/ltu-gobig

FIGDIR=$1; shift
echo "$(date) running ${FIGDIR}/prepare.py $*"
python "${FIGDIR}/prepare.py" "$@"
echo "$(date) done"
