#!/bin/bash
# Runs all test cases with 1 and 2 MPI ranks, <jobs> cases at a time (each case uses at most 2 cores).
# Usage: run_all.sh <cp2k binary> <output folder, e.g. outputs_current_master> <jobs>
# Environment: CP2K_DATA_DIR set, MPI and CP2K libraries loaded.
binary=$1; out=$2; jobs=$3
here=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for case in $(ls "$here/inputs"); do
  for ranks in 1 2; do
    echo "$case $ranks"
  done
done | xargs -P "$jobs" -L 1 bash -c 'bash "$0/run_one_case.sh" "$1" "$2" "$3" "$4"' "$here" "$binary" "$here/$out"
echo "all runs finished: $(date)"
