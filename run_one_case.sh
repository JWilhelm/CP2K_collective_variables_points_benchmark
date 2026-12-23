#!/bin/bash
# Runs debug.inp and md.inp of one test case with a given number of MPI ranks.
# Usage: run_one_case.sh <cp2k binary> <output folder> <case> <MPI ranks>
binary=$1; out=$2; case=$3; ranks=$4
here=$(cd "$(dirname "$0")" && pwd)
folder=$out/$case/np$ranks
mkdir -p "$folder"
cd "$folder" || exit 1
for run in debug md; do
  cp "$here/inputs/$case/$run.inp" .
  nice -n 10 mpirun --bind-to none -n "$ranks" "$binary" -i $run.inp -o $run.out > ${run}_stdout_stderr.txt 2>&1
  echo "exit code $?" >> ${run}_stdout_stderr.txt
done
rm -f ./*.restart ./*.restart.bak-*
