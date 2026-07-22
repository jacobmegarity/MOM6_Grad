#!/bin/bash
#SBATCH --job-name=glorys_array
#SBATCH --partition=normal
#SBATCH --mem=32GB
#SBATCH --time=2-00:00:00
#SBATCH --array=4-12%4
#SBATCH --output=glorys_%a.out

module load miniconda
cd /home/dal130844/work/MOM6/regional_setup

MONTH=$(printf "%02d" $SLURM_ARRAY_TASK_ID)
/home/dal130844/work/MOM6/regional_setup/env/bin/python download_glorys.py $MONTH
