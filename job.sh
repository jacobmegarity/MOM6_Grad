#!/bin/bash
#SBATCH --job-name=double_gyre
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=8
#SBATCH --mem=4GB
#SBATCH --time=2-00:00:00
#SBATCH --output=double_gyre_output.txt

module load netcdf-fortran
mpirun -n 8 ~/mom6_grad/MOM6-examples/src/MOM6/build/MOM6
