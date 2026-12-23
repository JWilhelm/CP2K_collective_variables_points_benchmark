# Collective variables: table of all test cases

A test case counts as right only if it is right with 1 and with 2 MPI ranks. Parts A to E are five separate pull requests: "part A" is the current CP2K master plus part A, "parts A and E" the current CP2K master plus both, "parts A to E" the current CP2K master plus all five. "Part D without the change of the derivative" is not a pull request: it shows the forces of POPULATION once the restraint no longer gives NaN. The column "part" names the pull request that makes the test case right ("only parts A to E together": right with all five, with no single part and not with parts A and E alone).

## Summary

- the current CP2K master: right in 43 of 123 test cases; right with the current CP2K master and wrong with this build: none.
- part A: right in 66 of 123 test cases; right with the current CP2K master and wrong with this build: none.
- part B: right in 54 of 123 test cases; right with the current CP2K master and wrong with this build: none.
- part C: right in 47 of 123 test cases; right with the current CP2K master and wrong with this build: none.
- part D: right in 47 of 123 test cases; right with the current CP2K master and wrong with this build: none.
- part E: right in 44 of 123 test cases; right with the current CP2K master and wrong with this build: none.
- parts A and E: right in 68 of 123 test cases; right with the current CP2K master and wrong with this build: none.
- parts A to E: right in 92 of 123 test cases; right with the current CP2K master and wrong with this build: none.
- part D without the change of the derivative: right in 43 of 123 test cases; right with the current CP2K master and wrong with this build: none.
- made right by part "A": 23 test cases.
- made right by part "B": 11 test cases.
- made right by part "C": 4 test cases.
- made right by part "D": 4 test cases.
- made right by part "E": 1 test case.
- made right by "A and E together": 1 test case.
- made right by "only parts A to E together": 5 test cases.
- wrong with all builds: 19 test cases (and 12 not run).

## Verdict of every build

| test case | part | the current CP2K master | part A | part B | part C | part D | part E | parts A and E | parts A to E | part D without the change of the derivative |
|---|---|---|---|---|---|---|---|---|---|---|
| DISTANCE__atoms | - | right | right | right | right | right | right | right | right | right |
| DISTANCE__atoms_other_numbers | - | right | right | right | right | right | right | right | right | right |
| DISTANCE__geo_in_order | - | right | right | right | right | right | right | right | right | right |
| DISTANCE__fix_in_order | - | right | right | right | right | right | right | right | right | right |
| DISTANCE__geo_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| DISTANCE__fix_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| ANGLE__atoms | - | right | right | right | right | right | right | right | right | right |
| ANGLE__atoms_other_numbers | - | right | right | right | right | right | right | right | right | right |
| ANGLE__geo_in_order | - | right | right | right | right | right | right | right | right | right |
| ANGLE__fix_in_order | - | right | right | right | right | right | right | right | right | right |
| ANGLE__geo_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| ANGLE__fix_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| TORSION__atoms | - | right | right | right | right | right | right | right | right | right |
| TORSION__atoms_other_numbers | - | right | right | right | right | right | right | right | right | right |
| TORSION__geo_in_order | - | right | right | right | right | right | right | right | right | right |
| TORSION__fix_in_order | - | right | right | right | right | right | right | right | right | right |
| TORSION__geo_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| TORSION__fix_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| COORDINATION__atoms | - | right | right | right | right | right | right | right | right | right |
| COORDINATION__atoms_other_numbers | - | right | right | right | right | right | right | right | right | right |
| COORDINATION__geo_in_order | - | right | right | right | right | right | right | right | right | right |
| COORDINATION__fix_in_order | - | right | right | right | right | right | right | right | right | right |
| COORDINATION__geo_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| COORDINATION__fix_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| COORDINATION_CHAIN__atoms | - | right | right | right | right | right | right | right | right | right |
| COORDINATION_CHAIN__atoms_other_numbers | - | right | right | right | right | right | right | right | right | right |
| COORDINATION_CHAIN__geo_in_order | - | right | right | right | right | right | right | right | right | right |
| COORDINATION_CHAIN__fix_in_order | - | right | right | right | right | right | right | right | right | right |
| COORDINATION_CHAIN__geo_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| COORDINATION_CHAIN__fix_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| DISTANCE_POINT_PLANE__atoms | - | right | right | right | right | right | right | right | right | right |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | right | right | right | right | right | right | right | right | right |
| DISTANCE_POINT_PLANE__geo_in_order | - | right | right | right | right | right | right | right | right | right |
| DISTANCE_POINT_PLANE__fix_in_order | - | right | right | right | right | right | right | right | right | right |
| DISTANCE_POINT_PLANE__geo_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| DISTANCE_POINT_PLANE__fix_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| ANGLE_PLANE_PLANE__atoms | C | WRONG | WRONG | WRONG | right | WRONG | WRONG | WRONG | right | WRONG |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | WRONG | WRONG | WRONG | right | WRONG | WRONG | WRONG | right | WRONG |
| ANGLE_PLANE_PLANE__geo_in_order | C | WRONG | WRONG | WRONG | right | WRONG | WRONG | WRONG | right | WRONG |
| ANGLE_PLANE_PLANE__fix_in_order | C | WRONG | WRONG | WRONG | right | WRONG | WRONG | WRONG | right | WRONG |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| BOND_ROTATION__atoms | - | right | right | right | right | right | right | right | right | right |
| BOND_ROTATION__atoms_other_numbers | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| BOND_ROTATION__geo_in_order | - | right | right | right | right | right | right | right | right | right |
| BOND_ROTATION__fix_in_order | - | right | right | right | right | right | right | right | right | right |
| BOND_ROTATION__geo_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| BOND_ROTATION__fix_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| DISTANCE_FUNCTION__atoms | - | right | right | right | right | right | right | right | right | right |
| DISTANCE_FUNCTION__atoms_other_numbers | - | right | right | right | right | right | right | right | right | right |
| DISTANCE_FUNCTION__geo_in_order | - | right | right | right | right | right | right | right | right | right |
| DISTANCE_FUNCTION__fix_in_order | - | right | right | right | right | right | right | right | right | right |
| DISTANCE_FUNCTION__geo_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| DISTANCE_FUNCTION__fix_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| QPARM__atoms | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| QPARM__atoms_other_numbers | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| QPARM__geo_in_order | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| QPARM__fix_in_order | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| QPARM__geo_reordered | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| QPARM__fix_reordered | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| POPULATION__atoms | D | WRONG | WRONG | WRONG | WRONG | right | WRONG | WRONG | right | WRONG |
| POPULATION__atoms_other_numbers | D | WRONG | WRONG | WRONG | WRONG | right | WRONG | WRONG | right | WRONG |
| POPULATION__geo_in_order | D | WRONG | WRONG | WRONG | WRONG | right | WRONG | WRONG | right | WRONG |
| POPULATION__fix_in_order | D | WRONG | WRONG | WRONG | WRONG | right | WRONG | WRONG | right | WRONG |
| POPULATION__geo_reordered | only parts A to E together | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| POPULATION__fix_reordered | only parts A to E together | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| GYRATION_RADIUS__atoms | - | right | right | right | right | right | right | right | right | right |
| GYRATION_RADIUS__atoms_other_numbers | - | right | right | right | right | right | right | right | right | right |
| GYRATION_RADIUS__geo_in_order | - | right | right | right | right | right | right | right | right | right |
| GYRATION_RADIUS__fix_in_order | - | right | right | right | right | right | right | right | right | right |
| GYRATION_RADIUS__geo_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| GYRATION_RADIUS__fix_reordered | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| XYZ_DIAG__atoms | - | right | right | right | right | right | right | right | right | right |
| XYZ_DIAG__atoms_other_numbers | - | right | right | right | right | right | right | right | right | right |
| XYZ_DIAG__geo_in_order | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| XYZ_DIAG__fix_in_order | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| XYZ_DIAG__geo_reordered | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| XYZ_DIAG__fix_reordered | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| XYZ_DIAG_ABSOLUTE__atoms | - | right | right | right | right | right | right | right | right | right |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | right | right | right | right | right | right | right | right | right |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | right | right | right | right | right | right | right | right | right |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | right | right | right | right | right | right | right | right | right |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | right | right | right | right | right | right | right | right | right |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | right | right | right | right | right | right | right | right | right |
| XYZ_OUTERDIAG__atoms | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| XYZ_OUTERDIAG__atoms_other_numbers | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| XYZ_OUTERDIAG__geo_in_order | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| XYZ_OUTERDIAG__fix_in_order | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| XYZ_OUTERDIAG__geo_reordered | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| XYZ_OUTERDIAG__fix_reordered | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| CONDITIONED_DISTANCE__atoms | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| RING_PUCKERING__atoms | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| RING_PUCKERING__atoms_other_numbers | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| RING_PUCKERING__geo_in_order | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| RING_PUCKERING__fix_in_order | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| RING_PUCKERING__geo_reordered | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| RING_PUCKERING__fix_reordered | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| COORDINATION__fix_point_and_kinds_to | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| COORDINATION__kinds_from_and_geo_points_to | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG |
| GYRATION_RADIUS__unused_point_and_kinds | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| DISTANCE_FUNCTION__geo_point_used_twice | A | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | WRONG | WRONG | WRONG | WRONG | WRONG | right | right | right | WRONG |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | WRONG | WRONG | WRONG | WRONG | WRONG | WRONG | right | right | WRONG |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | WRONG | WRONG | right | WRONG | WRONG | WRONG | WRONG | right | WRONG |
| WC__atoms | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| WC__atoms_other_numbers | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| WC__geo_in_order | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| WC__fix_in_order | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| WC__geo_reordered | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| WC__fix_reordered | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| HBP__atoms | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| HBP__atoms_other_numbers | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| HBP__geo_in_order | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| HBP__fix_in_order | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| HBP__geo_reordered | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| HBP__fix_reordered | not run | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |

## Numbers of every run

Columns: verdict | restraint energy in Hartree (must be 0.025; 6 x 0.025 in the test case with a restraint on each of six molecules) | largest difference between analytic force and finite difference in Hartree/bohr (tolerance 1e-06) | largest difference between the printed value of the collective variable and the hand-computed value over the MD frames in atomic units (tolerance 1.5e-05) | how the runs ended.

### the current CP2K master (`outputs_current_master.tar.xz`)

| test case | part | MPI ranks | verdict | restraint energy | force difference | value difference | runs |
|---|---|---|---|---|---|---|---|
| DISTANCE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__geo_reordered | A | 1 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__geo_reordered | A | 2 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__fix_reordered | A | 1 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| DISTANCE__fix_reordered | A | 2 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| ANGLE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__geo_reordered | A | 1 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__geo_reordered | A | 2 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| ANGLE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| TORSION__atoms | - | 1 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms | - | 2 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms_other_numbers | - | 1 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__atoms_other_numbers | - | 2 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__geo_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 1 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__geo_reordered | A | 2 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__fix_reordered | A | 1 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 2 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 1 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 2 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 1 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 2 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 1 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 2 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 1 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 2 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 1 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 2 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 1 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 2 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 1 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 2 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 2.8e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 2.8e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 3.6e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 3.6e-02 | 4.8e-06 | ok |
| BOND_ROTATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 1 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 6 (Aborted), no message in the output file |
| BOND_ROTATION__atoms_other_numbers | A | 2 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| BOND_ROTATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 1 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 2 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 1 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 2 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| QPARM__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__atoms | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| GYRATION_RADIUS__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 1 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 2 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 1 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 2 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| XYZ_DIAG__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_in_order | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_in_order | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__geo_reordered | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_reordered | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_reordered | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_reordered | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 1 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms | B | 2 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 1 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 2 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 1 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 2 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 1 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 2 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 1 | WRONG | 76.601513 | 1.5e+01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 2 | WRONG | 76.601513 | 1.5e+01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 1 | WRONG | 328.588334 | 1.0e+02 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 2 | WRONG | 328.588334 | 1.0e+02 | 0.0e+00 | ok |
| CONDITIONED_DISTANCE__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 1 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 2 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 1 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 2 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 1 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 2 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 1 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 2 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| COORDINATION__fix_point_and_kinds_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__fix_point_and_kinds_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 1 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 2 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 1 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 2 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 1 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 2 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 1 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 2 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| WC__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |

### part A (`outputs_part_A.tar.xz`)

| test case | part | MPI ranks | verdict | restraint energy | force difference | value difference | runs |
|---|---|---|---|---|---|---|---|
| DISTANCE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| ANGLE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| TORSION__atoms | - | 1 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms | - | 2 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms_other_numbers | - | 1 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__atoms_other_numbers | - | 2 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__geo_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 1 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 2 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 1 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 2 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 1 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 2 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 1 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 2 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| BOND_ROTATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| QPARM__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__atoms | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| GYRATION_RADIUS__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| XYZ_DIAG__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_in_order | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_in_order | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__geo_reordered | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_reordered | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_reordered | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_reordered | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 1 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms | B | 2 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 1 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 2 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 1 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 2 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 1 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 2 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 1 | WRONG | 76.601513 | 0.0e+00 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 2 | WRONG | 76.601513 | 0.0e+00 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 1 | WRONG | 328.588334 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 2 | WRONG | 328.588334 | 0.0e+00 | 0.0e+00 | ok |
| CONDITIONED_DISTANCE__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 1 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 2 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 1 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 2 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| COORDINATION__fix_point_and_kinds_to | A | 1 | right | 0.025000 | 0.0e+00 | 3.5e-06 | ok |
| COORDINATION__fix_point_and_kinds_to | A | 2 | right | 0.025000 | 0.0e+00 | 3.5e-06 | ok |
| COORDINATION__kinds_from_and_geo_points_to | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| COORDINATION__kinds_from_and_geo_points_to | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 1 | WRONG | - | - | 5.0e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 2 | WRONG | - | - | 5.0e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| GYRATION_RADIUS__unused_point_and_kinds | A | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| GYRATION_RADIUS__unused_point_and_kinds | A | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 1 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 2 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 1 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 2 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 1 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 2 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| WC__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |

### part B (`outputs_part_B.tar.xz`)

| test case | part | MPI ranks | verdict | restraint energy | force difference | value difference | runs |
|---|---|---|---|---|---|---|---|
| DISTANCE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__geo_reordered | A | 1 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__geo_reordered | A | 2 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__fix_reordered | A | 1 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| DISTANCE__fix_reordered | A | 2 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| ANGLE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__geo_reordered | A | 1 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__geo_reordered | A | 2 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| ANGLE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| TORSION__atoms | - | 1 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms | - | 2 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms_other_numbers | - | 1 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__atoms_other_numbers | - | 2 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__geo_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 1 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__geo_reordered | A | 2 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__fix_reordered | A | 1 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 2 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 1 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 2 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 1 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 2 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 1 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 2 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 1 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 2 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 1 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 2 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 1 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 2 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 1 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 2 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 2.8e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 2.8e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 3.6e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 3.6e-02 | 4.8e-06 | ok |
| BOND_ROTATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 1 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 6 (Aborted), no message in the output file |
| BOND_ROTATION__atoms_other_numbers | A | 2 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 6 (Aborted), no message in the output file |
| BOND_ROTATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 1 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 2 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 1 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 2 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| QPARM__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__atoms | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| GYRATION_RADIUS__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 1 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 2 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 1 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 2 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| XYZ_DIAG__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG__fix_in_order | B | 1 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_in_order | B | 2 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__geo_reordered | B | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG__geo_reordered | B | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG__fix_reordered | B | 1 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_reordered | B | 2 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 1 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 2 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 1 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 2 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| CONDITIONED_DISTANCE__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 1 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 2 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 1 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 2 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 1 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 2 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 1 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 2 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| COORDINATION__fix_point_and_kinds_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__fix_point_and_kinds_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 1 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 2 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 1 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 2 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 1 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 2 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 1 | right | 0.150000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 2 | right | 0.150000 | 0.0e+00 | 3.8e-06 | ok |
| WC__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |

### part C (`outputs_part_C.tar.xz`)

| test case | part | MPI ranks | verdict | restraint energy | force difference | value difference | runs |
|---|---|---|---|---|---|---|---|
| DISTANCE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__geo_reordered | A | 1 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__geo_reordered | A | 2 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__fix_reordered | A | 1 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| DISTANCE__fix_reordered | A | 2 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| ANGLE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__geo_reordered | A | 1 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__geo_reordered | A | 2 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| ANGLE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| TORSION__atoms | - | 1 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms | - | 2 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms_other_numbers | - | 1 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__atoms_other_numbers | - | 2 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__geo_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 1 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__geo_reordered | A | 2 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__fix_reordered | A | 1 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 2 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 1 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 2 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 1 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 2 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 1 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 2 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 1.5e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 1.5e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 3.1e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 3.1e-02 | 4.8e-06 | ok |
| BOND_ROTATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 1 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 6 (Aborted), no message in the output file |
| BOND_ROTATION__atoms_other_numbers | A | 2 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 6 (Aborted), no message in the output file |
| BOND_ROTATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 1 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 2 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 1 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 2 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| QPARM__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__atoms | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| GYRATION_RADIUS__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 1 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 2 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 1 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 2 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| XYZ_DIAG__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_in_order | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_in_order | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__geo_reordered | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_reordered | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_reordered | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_reordered | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 1 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms | B | 2 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 1 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 2 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 1 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 2 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 1 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 2 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 1 | WRONG | 76.601513 | 1.5e+01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 2 | WRONG | 76.601513 | 1.5e+01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 1 | WRONG | 328.588334 | 1.0e+02 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 2 | WRONG | 328.588334 | 1.0e+02 | 0.0e+00 | ok |
| CONDITIONED_DISTANCE__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 1 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 2 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 1 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 2 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 1 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 2 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 1 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 2 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| COORDINATION__fix_point_and_kinds_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__fix_point_and_kinds_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 1 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 2 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 1 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 2 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 1 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 2 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 1 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 2 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| WC__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |

### part D (`outputs_part_D.tar.xz`)

| test case | part | MPI ranks | verdict | restraint energy | force difference | value difference | runs |
|---|---|---|---|---|---|---|---|
| DISTANCE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__geo_reordered | A | 1 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__geo_reordered | A | 2 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__fix_reordered | A | 1 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| DISTANCE__fix_reordered | A | 2 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| ANGLE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__geo_reordered | A | 1 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__geo_reordered | A | 2 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| ANGLE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| TORSION__atoms | - | 1 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms | - | 2 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms_other_numbers | - | 1 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__atoms_other_numbers | - | 2 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__geo_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 1 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__geo_reordered | A | 2 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__fix_reordered | A | 1 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 2 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 1 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 2 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 1 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 2 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 1 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 2 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 1 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 2 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 1 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 2 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 1 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 2 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 1 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 2 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 2.8e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 2.8e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 3.6e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 3.6e-02 | 4.8e-06 | ok |
| BOND_ROTATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 1 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 6 (Aborted), no message in the output file |
| BOND_ROTATION__atoms_other_numbers | A | 2 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 6 (Aborted), no message in the output file |
| BOND_ROTATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 1 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 2 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 1 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 2 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| QPARM__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__atoms | D | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| POPULATION__atoms | D | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| POPULATION__atoms_other_numbers | D | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| POPULATION__atoms_other_numbers | D | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| POPULATION__geo_in_order | D | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| POPULATION__geo_in_order | D | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| POPULATION__fix_in_order | D | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| POPULATION__fix_in_order | D | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| POPULATION__geo_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 6.6e-03 | 4.5e-06 | ok |
| POPULATION__geo_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 6.6e-03 | 4.5e-06 | ok |
| POPULATION__fix_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 1.1e-02 | 4.6e-06 | ok |
| POPULATION__fix_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 1.1e-02 | 4.6e-06 | ok |
| GYRATION_RADIUS__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 1 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 2 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 1 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 2 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| XYZ_DIAG__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_in_order | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_in_order | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__geo_reordered | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_reordered | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_reordered | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_reordered | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 1 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms | B | 2 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 1 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 2 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 1 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 2 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 1 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 2 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 1 | WRONG | 76.601513 | 1.5e+01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 2 | WRONG | 76.601513 | 1.5e+01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 1 | WRONG | 328.588334 | 1.0e+02 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 2 | WRONG | 328.588334 | 1.0e+02 | 0.0e+00 | ok |
| CONDITIONED_DISTANCE__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 1 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 2 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 1 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 2 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 1 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 2 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 1 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 2 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| COORDINATION__fix_point_and_kinds_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__fix_point_and_kinds_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 1 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 2 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 1 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 2 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 1 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 2 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 1 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 2 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| WC__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |

### part E (`outputs_part_E.tar.xz`)

| test case | part | MPI ranks | verdict | restraint energy | force difference | value difference | runs |
|---|---|---|---|---|---|---|---|
| DISTANCE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__geo_reordered | A | 1 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__geo_reordered | A | 2 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__fix_reordered | A | 1 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| DISTANCE__fix_reordered | A | 2 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| ANGLE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__geo_reordered | A | 1 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__geo_reordered | A | 2 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| ANGLE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| TORSION__atoms | - | 1 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms | - | 2 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms_other_numbers | - | 1 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__atoms_other_numbers | - | 2 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__geo_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 1 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__geo_reordered | A | 2 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__fix_reordered | A | 1 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 2 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 1 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 2 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 1 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 2 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 1 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 2 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 1 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 2 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 1 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 2 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 1 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 2 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 1 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 2 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 2.8e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 2.8e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 3.6e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 3.6e-02 | 4.8e-06 | ok |
| BOND_ROTATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 1 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 6 (Aborted), no message in the output file |
| BOND_ROTATION__atoms_other_numbers | A | 2 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| BOND_ROTATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 1 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 2 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 1 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 2 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| QPARM__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__atoms | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| GYRATION_RADIUS__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 1 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 2 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 1 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 2 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| XYZ_DIAG__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_in_order | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_in_order | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__geo_reordered | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_reordered | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_reordered | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_reordered | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 1 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms | B | 2 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 1 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 2 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 1 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 2 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 1 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 2 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 1 | WRONG | 76.601513 | 1.5e+01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 2 | WRONG | 76.601513 | 1.5e+01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 1 | WRONG | 328.588334 | 1.0e+02 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 2 | WRONG | 328.588334 | 1.0e+02 | 0.0e+00 | ok |
| CONDITIONED_DISTANCE__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 1 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 2 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 1 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 2 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 1 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 2 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 1 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 2 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| COORDINATION__fix_point_and_kinds_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__fix_point_and_kinds_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 1 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 2 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 1 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 2 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| WC__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |

### parts A and E (`outputs_parts_A_and_E.tar.xz`)

| test case | part | MPI ranks | verdict | restraint energy | force difference | value difference | runs |
|---|---|---|---|---|---|---|---|
| DISTANCE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| ANGLE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| TORSION__atoms | - | 1 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms | - | 2 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms_other_numbers | - | 1 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__atoms_other_numbers | - | 2 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__geo_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 1 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 2 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 1 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 2 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 1 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 2 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 1 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 2 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| BOND_ROTATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| QPARM__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__atoms | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__atoms_other_numbers | D | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_in_order | D | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_in_order | D | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__geo_reordered | only parts A to E together | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 1 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_reordered | only parts A to E together | 2 | WRONG | - | - | 4.6e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| GYRATION_RADIUS__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| XYZ_DIAG__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_in_order | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_in_order | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__geo_reordered | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_reordered | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_reordered | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_reordered | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 1 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms | B | 2 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 1 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 2 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 1 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 2 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 1 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 2 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 1 | WRONG | 76.601513 | 0.0e+00 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 2 | WRONG | 76.601513 | 0.0e+00 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 1 | WRONG | 328.588334 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 2 | WRONG | 328.588334 | 0.0e+00 | 0.0e+00 | ok |
| CONDITIONED_DISTANCE__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 1 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 2 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 1 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 2 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| COORDINATION__fix_point_and_kinds_to | A | 1 | right | 0.025000 | 0.0e+00 | 3.5e-06 | ok |
| COORDINATION__fix_point_and_kinds_to | A | 2 | right | 0.025000 | 0.0e+00 | 3.5e-06 | ok |
| COORDINATION__kinds_from_and_geo_points_to | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| COORDINATION__kinds_from_and_geo_points_to | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Potential energy is an abnormal value (NaN/Inf). force_env_methods.F:446 |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 1 | WRONG | - | - | 5.0e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 2 | WRONG | - | - | 5.0e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| GYRATION_RADIUS__unused_point_and_kinds | A | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| GYRATION_RADIUS__unused_point_and_kinds | A | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 1 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 2 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| WC__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |

### parts A to E (`outputs_parts_A_to_E.tar.xz`)

| test case | part | MPI ranks | verdict | restraint energy | force difference | value difference | runs |
|---|---|---|---|---|---|---|---|
| DISTANCE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| ANGLE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| TORSION__atoms | - | 1 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms | - | 2 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms_other_numbers | - | 1 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__atoms_other_numbers | - | 2 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__geo_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| BOND_ROTATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| QPARM__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__atoms | D | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| POPULATION__atoms | D | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| POPULATION__atoms_other_numbers | D | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| POPULATION__atoms_other_numbers | D | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| POPULATION__geo_in_order | D | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| POPULATION__geo_in_order | D | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| POPULATION__fix_in_order | D | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| POPULATION__fix_in_order | D | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| POPULATION__geo_reordered | only parts A to E together | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| POPULATION__geo_reordered | only parts A to E together | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| POPULATION__fix_reordered | only parts A to E together | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| POPULATION__fix_reordered | only parts A to E together | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| GYRATION_RADIUS__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| XYZ_DIAG__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG__fix_in_order | B | 1 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_in_order | B | 2 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__geo_reordered | B | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG__geo_reordered | B | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG__fix_reordered | B | 1 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_reordered | B | 2 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 1 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 2 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 1 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 2 | right | 0.025000 | 0.0e+00 | 0.0e+00 | ok |
| CONDITIONED_DISTANCE__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 1 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 2 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 1 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 2 | WRONG | - | - | 3.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| COORDINATION__fix_point_and_kinds_to | A | 1 | right | 0.025000 | 0.0e+00 | 3.5e-06 | ok |
| COORDINATION__fix_point_and_kinds_to | A | 2 | right | 0.025000 | 0.0e+00 | 3.5e-06 | ok |
| COORDINATION__kinds_from_and_geo_points_to | A | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| COORDINATION__kinds_from_and_geo_points_to | A | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 1 | WRONG | - | - | 5.0e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 2 | WRONG | - | - | 5.0e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| GYRATION_RADIUS__unused_point_and_kinds | A | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| GYRATION_RADIUS__unused_point_and_kinds | A | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 1 | right | 0.150000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 2 | right | 0.150000 | 0.0e+00 | 3.8e-06 | ok |
| WC__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |

### part D without the change of the derivative (`outputs_part_D_only_N0_and_SIGMA_copied.tar.xz`)

| test case | part | MPI ranks | verdict | restraint energy | force difference | value difference | runs |
|---|---|---|---|---|---|---|---|
| DISTANCE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.2e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| DISTANCE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| DISTANCE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE__geo_reordered | A | 1 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__geo_reordered | A | 2 | WRONG | 0.025000 | 7.1e-02 | 4.9e-06 | ok |
| DISTANCE__fix_reordered | A | 1 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| DISTANCE__fix_reordered | A | 2 | WRONG | 0.025000 | 1.5e-01 | 4.3e-06 | ok |
| ANGLE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 2.4e-06 | ok |
| ANGLE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| ANGLE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| ANGLE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| ANGLE__geo_reordered | A | 1 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__geo_reordered | A | 2 | WRONG | 0.025000 | 6.7e-03 | 3.9e-06 | ok |
| ANGLE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| ANGLE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.5e-03 | 5.0e-06 | ok |
| TORSION__atoms | - | 1 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms | - | 2 | right | 0.025000 | 1.0e-08 | 4.6e-06 | ok |
| TORSION__atoms_other_numbers | - | 1 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__atoms_other_numbers | - | 2 | right | 0.025000 | 1.0e-08 | 5.0e-06 | ok |
| TORSION__geo_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 1 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__fix_in_order | - | 2 | right | 0.025000 | 1.0e-08 | 4.5e-06 | ok |
| TORSION__geo_reordered | A | 1 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__geo_reordered | A | 2 | WRONG | 0.025000 | 2.4e-02 | 4.9e-06 | ok |
| TORSION__fix_reordered | A | 1 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| TORSION__fix_reordered | A | 2 | WRONG | 0.025000 | 3.8e-02 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.5e-06 | ok |
| COORDINATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 1 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__geo_reordered | A | 2 | WRONG | 0.025000 | 8.9e-03 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 1 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION__fix_reordered | A | 2 | WRONG | 0.025000 | 2.0e-02 | 4.7e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.6e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 5.0e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__geo_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 1 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| COORDINATION_CHAIN__fix_reordered | A | 2 | WRONG | 0.025000 | 2.6e-02 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.4e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 1 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__geo_reordered | A | 2 | WRONG | 0.025000 | 1.1e-01 | 4.8e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 1 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| DISTANCE_POINT_PLANE__fix_reordered | A | 2 | WRONG | 0.025000 | 6.6e-02 | 3.9e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 1 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms | C | 2 | WRONG | 0.025000 | 3.4e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 1 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__atoms_other_numbers | C | 2 | WRONG | 0.025000 | 1.8e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 1 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_in_order | C | 2 | WRONG | 0.025000 | 2.0e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 1 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__fix_in_order | C | 2 | WRONG | 0.025000 | 2.6e-02 | 4.7e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 2.8e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__geo_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 2.8e-02 | 4.9e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 3.6e-02 | 4.8e-06 | ok |
| ANGLE_PLANE_PLANE__fix_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 3.6e-02 | 4.8e-06 | ok |
| BOND_ROTATION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.3e-06 | ok |
| BOND_ROTATION__atoms_other_numbers | A | 1 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 6 (Aborted), no message in the output file |
| BOND_ROTATION__atoms_other_numbers | A | 2 | WRONG | - | 2.4e-02 | - | md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| BOND_ROTATION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 1 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__geo_reordered | A | 2 | WRONG | 0.025000 | 6.1e-03 | 4.4e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| BOND_ROTATION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-02 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.6e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 1 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__geo_reordered | A | 2 | WRONG | 0.025000 | 7.3e-02 | 4.0e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 1 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| DISTANCE_FUNCTION__fix_reordered | A | 2 | WRONG | 0.025000 | 1.4e-01 | 3.4e-06 | ok |
| QPARM__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.5e-06 | debug.inp: abort: molecule type, but the atoms specified in the constraint and the atoms defined for the molecule DO NOT match! This could be very probable due to a wrong connectivity, or an error in the constraint spe |
| QPARM__geo_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_in_order | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__geo_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 1 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| QPARM__fix_reordered | not fixed | 2 | WRONG | - | - | 4.7e-06 | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__atoms | D | 1 | WRONG | 0.025000 | 7.5e-03 | 4.8e-06 | ok |
| POPULATION__atoms | D | 2 | WRONG | 0.025000 | 7.5e-03 | 4.8e-06 | ok |
| POPULATION__atoms_other_numbers | D | 1 | WRONG | 0.025000 | 9.3e-03 | 4.8e-06 | ok |
| POPULATION__atoms_other_numbers | D | 2 | WRONG | 0.025000 | 9.3e-03 | 4.8e-06 | ok |
| POPULATION__geo_in_order | D | 1 | WRONG | 0.025000 | 1.3e-02 | 4.5e-06 | ok |
| POPULATION__geo_in_order | D | 2 | WRONG | 0.025000 | 1.3e-02 | 4.5e-06 | ok |
| POPULATION__fix_in_order | D | 1 | WRONG | 0.025000 | 1.3e-02 | 4.6e-06 | ok |
| POPULATION__fix_in_order | D | 2 | WRONG | 0.025000 | 1.3e-02 | 4.6e-06 | ok |
| POPULATION__geo_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 1.3e-02 | 4.5e-06 | ok |
| POPULATION__geo_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 1.3e-02 | 4.5e-06 | ok |
| POPULATION__fix_reordered | only parts A to E together | 1 | WRONG | 0.025000 | 1.4e-02 | 4.6e-06 | ok |
| POPULATION__fix_reordered | only parts A to E together | 2 | WRONG | 0.025000 | 1.4e-02 | 4.6e-06 | ok |
| GYRATION_RADIUS__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.8e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 2.1e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 4.7e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 1 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__geo_reordered | A | 2 | WRONG | 0.025000 | 1.3e-02 | 4.9e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 1 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| GYRATION_RADIUS__fix_reordered | A | 2 | WRONG | 0.025000 | 3.7e-02 | 4.4e-06 | ok |
| XYZ_DIAG__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.9e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_in_order | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_in_order | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_in_order | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__geo_reordered | B | 1 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__geo_reordered | B | 2 | WRONG | 17.514156 | 1.0e-08 | 4.5e-06 | ok |
| XYZ_DIAG__fix_reordered | B | 1 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG__fix_reordered | B | 2 | WRONG | 301.627447 | 0.0e+00 | 0.0e+00 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 1 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms | - | 2 | right | 0.025000 | 0.0e+00 | 4.5e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 1 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__atoms_other_numbers | - | 2 | right | 0.025000 | 0.0e+00 | 4.1e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_in_order | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__geo_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.9e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 1 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_DIAG_ABSOLUTE__fix_reordered | - | 2 | right | 0.025000 | 0.0e+00 | 3.4e-06 | ok |
| XYZ_OUTERDIAG__atoms | B | 1 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms | B | 2 | WRONG | 0.025000 | 0.0e+00 | 4.5e-03 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 1 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__atoms_other_numbers | B | 2 | WRONG | 0.025000 | 0.0e+00 | 1.8e-01 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 1 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_in_order | B | 2 | WRONG | 0.025000 | 2.1e-01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 1 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_in_order | B | 2 | WRONG | 0.025000 | 5.5e-01 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 1 | WRONG | 76.601513 | 1.5e+01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__geo_reordered | B | 2 | WRONG | 76.601513 | 1.5e+01 | 2.6e-03 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 1 | WRONG | 328.588334 | 1.0e+02 | 0.0e+00 | ok |
| XYZ_OUTERDIAG__fix_reordered | B | 2 | WRONG | 328.588334 | 1.0e+02 | 0.0e+00 | ok |
| CONDITIONED_DISTANCE__atoms | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 4.9e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 1 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_in_order | not fixed | 2 | WRONG | - | - | 5.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 1 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_in_order | not fixed | 2 | WRONG | - | - | 6.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 1 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__geo_reordered | not fixed | 2 | WRONG | - | - | 2.8e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 1 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| CONDITIONED_DISTANCE__fix_reordered | not fixed | 2 | WRONG | - | - | 3.6e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 1 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms | not fixed | 2 | WRONG | - | - | 4.8e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 1 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__atoms_other_numbers | not fixed | 2 | WRONG | - | - | 3.6e-06 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_in_order | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_in_order | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 1 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__geo_reordered | not fixed | 2 | WRONG | - | - | 8.2e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 1 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| RING_PUCKERING__fix_reordered | not fixed | 2 | WRONG | - | - | 4.0e+00 | debug.inp: abort: Unknown colvar type subsys/molecule_kind_types.F:294 |
| COORDINATION__fix_point_and_kinds_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__fix_point_and_kinds_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| COORDINATION__kinds_from_and_geo_points_to | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| POPULATION__fix_point_and_kinds_to | only parts A to E together | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| CONDITIONED_DISTANCE__fix_point_and_kinds | not fixed | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 1 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| GYRATION_RADIUS__unused_point_and_kinds | A | 2 | WRONG | - | - | - | debug.inp: crash, signal 11 (Segmentation fault), no message in the output file; md.inp: crash, signal 11 (Segmentation fault), no message in the output file |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 1 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| DISTANCE_FUNCTION__geo_point_used_twice | A | 2 | WRONG | 0.025000 | 5.5e-02 | 4.9e-06 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 1 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__atoms_and_kinds_to_b | E | 2 | WRONG | 0.046984 | 0.0e+00 | 1.9e-01 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 1 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| COORDINATION_CHAIN__geo_points_and_kinds_to_b | A and E together | 2 | WRONG | 0.534027 | 0.0e+00 | 1.8e+00 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 1 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| XYZ_DIAG__atoms_restraint_on_every_molecule | B | 2 | WRONG | 8902.927677 | 4.0e-08 | 3.8e-06 | ok |
| WC__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| WC__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__atoms_other_numbers | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_in_order | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__geo_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |
| HBP__fix_reordered | not run | - | NOT RUN | - | - | - | not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K |

