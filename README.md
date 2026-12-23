# CP2K benchmark: collective variables with &POINT groups

First report of CP2K issue 4125: a `&COORDINATION` collective variable between a `&POINT` of `TYPE FIX_POINT`
(`POINTS_FROM 1`) and all atoms of a kind (`KINDS_TO O`) stops without a message in the output file. The run ends
with a segmentation fault that is only written to the terminal.

A collective variable (`&COLVAR`) can be defined with atoms or with `&POINT` sections (the centre of a group of
atoms, `TYPE GEO_CENTER`, or a fixed position, `TYPE FIX_POINT`). With `&POINT` sections all numbers in the lists
of the collective variable are numbers of points.

## Test set

Fixed before the runs: every collective-variable type of CP2K whose input has a `&POINT` section (17 types;
`COORDINATION` also as chain, `XYZ_DIAG` also with absolute position: 19 variants), each in six ways to define its
groups:

| name | groups of the collective variable |
|---|---|
| `atoms` | atoms 1, 2, 3, ..., no `&POINT` (control) |
| `atoms_other_numbers` | atoms 5, 9, 2, 11, 7, 4, no `&POINT` (control) |
| `geo_in_order` | centres of groups of 1 to 3 atoms with weights, points used in the order of their definition |
| `fix_in_order` | the first point is a fixed position, the others centres; same order |
| `geo_reordered` | as `geo_in_order`, but the `&POINT` sections written in the opposite order (`POINTS 2 1`) |
| `fix_reordered` | as `fix_in_order`, `&POINT` sections in the opposite order |

plus six special cases: `KINDS_*` keywords together with `&POINT` sections (`COORDINATION` with a fixed point and
`KINDS_TO` as in the issue, `COORDINATION` with `KINDS_FROM` and points, `POPULATION`, `CONDITIONED_DISTANCE`,
`GYRATION_RADIUS`) and a `DISTANCE_FUNCTION` in which one point is used twice. This gives 19 x 6 + 6 = 120 test
cases. Nothing was removed after the runs. The control `atoms_other_numbers` was added while the first runs were
still going and before any result was read.

Three test cases were added after a review of the fix found two more errors by reading the code (123 test cases
in total): `COORDINATION` chain with `KINDS_TO_B` as the only `KINDS_*` keyword, with atoms and with points, and
`XYZ_DIAG__atoms_restraint_on_every_molecule`, a restraint on `XYZ_DIAG` put on every molecule of a molecule kind
(`MOLECULE 1` instead of `INTERMOLECULAR`; the atoms get molecule names in `&COORD`, which makes the six Ar atoms
six molecules of one kind; the restraint energy must be 6 x 0.025 Hartree).

The system is the same in all cases: 6 Ar and 6 Ne atoms with a Lennard-Jones force field in a cubic box of
14 Angstrom (`cases.json` holds the coordinates). Every test case has two inputs, each run with 1 and with
2 MPI ranks:

- `debug.inp`: `RUN_TYPE DEBUG` with a harmonic restraint on the collective variable (K = 0.1 Hartree). The
  restraint is centred at the hand-computed value + 0.5, so the restraint energy must be 0.025 Hartree; the analytic
  forces are compared with finite differences of the energy.
- `md.inp`: 6 MD steps with metadynamics on the collective variable (60 steps for `XYZ_OUTERDIAG`, a product of
  two displacements that is still close to zero after 6 steps); the value CP2K prints at every step is
  compared with the value computed by hand in `make_inputs.py` (`reference_value`) from the coordinates CP2K
  prints for the same step.

A test case is right when all four runs end normally, the restraint energy is 0.025 Hartree within 1e-6
(6 x 0.025 Hartree in the test case with a restraint on each of six molecules), the
largest force difference is below 1e-6 Hartree/bohr and the largest value difference is below 1.5e-5 (CP2K prints
five decimals).

## Result

The errors are fixed in separate pull requests, called parts here:

| part | what it fixes |
|---|---|
| A | crash of issue 4125 (`KINDS_*` with `&POINT`), wrong forces when the `&POINT` sections are listed in another order than they are used, `BOND_ROTATION` with other atoms than 1 to 4 |
| B | start positions of `XYZ_DIAG` and `XYZ_OUTERDIAG` (restraints on points and on every molecule of a kind; `XYZ_OUTERDIAG` zero in metadynamics) |
| C | forces of `ANGLE_PLANE_PLANE` on the atoms of the second plane |
| D | `POPULATION`: NaN in a restraint, forces without the normalisation factor of the Gaussian |
| E | `KINDS_TO_B` as the only `KINDS_*` keyword of `COORDINATION` |

Each build is the current CP2K master (commit a959cb8435) plus the named parts.

| build | right |
|---|---|
| the current CP2K master | 43 of 123 |
| part A | 66 of 123 |
| part B | 54 of 123 |
| part C | 47 of 123 |
| part D | 47 of 123 |
| part E | 44 of 123 |
| parts A and E | 68 of 123 |
| parts A to E | 92 of 123 |
| part D without the change of the derivative (not a pull request) | 43 of 123 |

No test case that is right with the current CP2K master is wrong with one of the other builds. The last build
has only the two lines of part D that copy `N0` and `SIGMA` of `POPULATION` to a restraint: the restraint no longer
gives NaN, and the analytic forces differ from the finite differences by the factor that the second change of
part D removes (test case `POPULATION__atoms`, total force on atom 1 in x: -0.01489880 against -0.00743556
Hartree/bohr). Of the 31 test cases that are not right with parts A to E together, 12 were not run and 19 are
the restraints on `QPARM`, `CONDITIONED_DISTANCE` and `RING_PUCKERING` of the table below.

What is wrong with the current CP2K master (80 test cases; table of all test cases in `table_all_cases.md`):

| test cases | what happens | fixed by |
|---|---|---|
| `KINDS_*` together with `&POINT` (3 special cases: `COORDINATION` with a fixed point and `KINDS_TO` as in the issue, `COORDINATION` with `KINDS_FROM` and points, `GYRATION_RADIUS`) | segmentation fault: the atom numbers found for the kinds are read as point numbers | part A |
| points in opposite order, 9 types (18 cases), and one point used twice (1 case) | values right, forces wrong by 0.006 to 0.15 Hartree/bohr: the force of a group is put on the atoms of the point with the same position in the list of `&POINT` sections | part A |
| `BOND_ROTATION` with atoms 5, 9, 2, 11 (1 case) | crash or abort: the derivative is stored at the atom number instead of positions 1 to 4 | part A |
| `KINDS_TO_B` as the only `KINDS_*` keyword with atoms (1 case) | the keyword is ignored without a message: the value is that of a plain coordination number (0.27571 instead of 0.46116) | part E |
| `KINDS_TO_B` as the only `KINDS_*` keyword with points (1 case) | as the row above (value wrong by 1.8); with part E alone a segmentation fault as in the first row | parts A and E together |
| `CONDITIONED_DISTANCE` (6 cases, and the special case with `KINDS_*`) and `RING_PUCKERING` (6 cases) | with points the value is wrong by 3 to 8 atomic units: `CONDITIONED_DISTANCE` reads atom positions instead of points, `RING_PUCKERING` never reads its `&POINT` sections. A restraint on these two types stops with "Unknown colvar type" (also without points) | values right with part A in all 13 cases; the restraint is still not available, so the cases stay "not right" |
| `XYZ_DIAG` with points in a restraint (4 cases) and on every molecule of a kind (1 case), `XYZ_OUTERDIAG` (6 cases) | wrong start positions of the restraint (restraint energy 17.5 and 8902.9 Hartree instead of 0.025 and 0.15); `XYZ_OUTERDIAG` stays zero in metadynamics | part B |
| `ANGLE_PLANE_PLANE` with atoms and with points in order (4 cases) | forces on the atoms of the second plane wrong by 0.02 to 0.04 Hartree/bohr | part C |
| `ANGLE_PLANE_PLANE` with points in opposite order (2 cases) | as the row above, and the forces are put on the atoms of the wrong point | right with parts A to E together |
| `POPULATION` with atoms and with points in order (4 cases) | restraint gives NaN; with `N0` and `SIGMA` copied to the restraint (build "part D without the change of the derivative") the forces are wrong by the factor sqrt(2 pi) SIGMA = 2.005 | part D |
| `POPULATION` with points in opposite order (2 cases) and with `KINDS_TO` and a fixed point (1 case) | as the row above, and the errors of the first two rows | right with parts A to E together |
| `QPARM` (6 cases, also without points) | restraint aborts or crashes, forces wrong | not fixed in parts A to E |
| `WC`, `HBP` (12 cases) | not run: they need the Wannier centres of a Quickstep run and have no derivative in CP2K; counted as not right | not run |

The results are the same with 1 and with 2 MPI ranks.

## Files

- `make_inputs.py` writes `inputs/<case>/debug.inp`, `inputs/<case>/md.inp` and `cases.json`; it also holds the
  hand-coded formulas of the collective variables.
- `run_all.sh <cp2k binary> <output folder> <jobs>` runs all cases with 1 and 2 MPI ranks (`run_one_case.sh` runs
  one).
- `outputs_current_master.tar.xz`, `outputs_part_A.tar.xz` to `outputs_part_E.tar.xz`, `outputs_parts_A_and_E.tar.xz`,
  `outputs_parts_A_to_E.tar.xz`, `outputs_part_D_only_N0_and_SIGMA_copied.tar.xz`: outputs of all runs of a build
  (no restart files); unpack with `tar xJf`.
- `make_table.py` reads the archives and writes `table_all_cases.md`.
- `neutral_paths.py <account name> <scratch path>` was run on all files: the account name and the scratch path
  of the cluster, which CP2K prints in the header of every output, are replaced by `user` and `/scratch/...`.

Runs: login node of the Otus cluster (PC2 Paderborn), CP2K built with GCC 14.3 and OpenMPI (psmp), 23 Dec 2026.
