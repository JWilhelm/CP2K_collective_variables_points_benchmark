#!/usr/bin/env python3
"""Writes all CP2K inputs of the benchmark "collective variables with &POINT groups" and holds the
hand-coded reference formulas of the collective variables (also used by make_table.py).

Test set (fixed before the runs): every collective-variable type of CP2K that accepts &POINT sections
x six ways to define its groups (two controls with atoms and without &POINT, centres of atom groups,
a fixed point, both again with the &POINT sections written in the opposite order) plus six special cases
(KINDS_* keywords together with &POINT as in issue 4125, one point used twice).  Per case two inputs:
  debug.inp  RUN_TYPE DEBUG with a harmonic restraint on the collective variable
             (analytic forces against finite differences of the energy)
  md.inp     6 MD steps with metadynamics on the collective variable
             (value printed by CP2K against the value computed here from the printed coordinates)
Usage: python3 make_inputs.py   (writes inputs/<case>/debug.inp, inputs/<case>/md.inp, cases.json)
"""
import json
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR_IN_ANGSTROM = 0.52917720859  # a_bohr of CP2K (src/common/physcon.F)
BOX_ANGSTROM = 14.0
N_ATOMS = 12
KINDS = ["Ar"] * 6 + ["Ne"] * 6  # atoms 1-6 Ar, atoms 7-12 Ne
MASS = {"Ar": 39.948, "Ne": 20.1797}
RESTRAINT_K = 0.1  # Hartree per (unit of the collective variable)^2
TARGET_MINUS_VALUE = 0.5  # restraint target = reference value + 0.5, so the restraint energy must be K*0.25
MD_STEPS = 6
# XYZ_OUTERDIAG is a product of two displacements from the start: after 6 steps it is only 5e-5, close to the
# tolerance of the value check. Its MD runs are ten times longer, which gives values of several 1e-3.
MD_STEPS_OF_TYPE = {"XYZ_OUTERDIAG": 60}


def start_coordinates():
    """12 atoms inside a 6 Angstrom cube in the middle of the box, pair distances of at least 3.2 Angstrom."""
    rng = random.Random(4125)
    atoms = []
    while len(atoms) < N_ATOMS:
        trial = [round(rng.uniform(4.0, 10.0), 3) for _ in range(3)]
        if all(math.dist(trial, other) >= 3.2 for other in atoms):
            atoms.append(trial)
    return atoms


# ---------------------------------------------------------------------------------------------------
# groups ("slots") a collective variable is built from
# ---------------------------------------------------------------------------------------------------
FIXED_POINT_ANGSTROM = [6.2, 7.4, 5.9]
GEO_SLOTS = [
    {"type": "geo", "atoms": [1, 7], "weights": [0.7, 0.3]},
    {"type": "geo", "atoms": [2], "weights": None},
    {"type": "geo", "atoms": [3, 8, 9], "weights": [0.5, 0.3, 0.2]},
    {"type": "geo", "atoms": [4, 10], "weights": None},
    {"type": "geo", "atoms": [5], "weights": None},
    {"type": "geo", "atoms": [6, 11, 12], "weights": None},
]
FIX_SLOT = {"type": "fix", "xyz": FIXED_POINT_ANGSTROM}
ATOMS_OTHER_NUMBERS = [5, 9, 2, 11, 7, 4]  # control without &POINT whose atoms are not atoms 1, 2, 3, ...


def atom_slot(i):
    return {"type": "atom", "atom": i}


def slot_position(slot, coords):
    """Position (Angstrom) of one group: an atom, the weighted centre of atoms, or the fixed point."""
    if slot["type"] == "atom":
        return list(coords[slot["atom"] - 1])
    if slot["type"] == "fix":
        return list(slot["xyz"])
    n = len(slot["atoms"])
    weights = slot["weights"] or [1.0 / n] * n
    return [sum(w * coords[a - 1][k] for a, w in zip(slot["atoms"], weights)) for k in range(3)]


def slot_mass(slot):
    """Mass CP2K assigns to a group (GYRATION_RADIUS): atom mass, weighted mass of the centre, 0 for a fixed point."""
    if slot["type"] == "atom":
        return MASS[KINDS[slot["atom"] - 1]]
    if slot["type"] == "fix":
        return 0.0
    n = len(slot["atoms"])
    weights = slot["weights"] or [1.0 / n] * n
    return sum(w * MASS[KINDS[a - 1]] for a, w in zip(slot["atoms"], weights))


# ---------------------------------------------------------------------------------------------------
# collective-variable types: roles (keyword -> number of groups), further keywords, reference formula
# ---------------------------------------------------------------------------------------------------
R0_ANGSTROM = 4.0
NN, ND = 6, 12
QPARM_RCUT, QPARM_RSTART, QPARM_L = 7.0, 4.0, 4
POPULATION_R0_BOHR, POPULATION_N0, POPULATION_SIGMA = 7.5, 2, 0.8
CONDITIONED_LAMBDA = 1.5

TYPES = {
    # name: (section, [(role keyword, number of groups)], extra keyword lines)
    "DISTANCE": ("DISTANCE", [("ATOMS", 2)], []),
    "ANGLE": ("ANGLE", [("ATOMS", 3)], []),
    "TORSION": ("TORSION", [("ATOMS", 4)], []),
    "COORDINATION": ("COORDINATION", [("ATOMS_FROM", 2), ("ATOMS_TO", 3)],
                     [f"R0 [angstrom] {R0_ANGSTROM}", f"NN {NN}", f"ND {ND}"]),
    "COORDINATION_CHAIN": ("COORDINATION", [("ATOMS_FROM", 1), ("ATOMS_TO", 2), ("ATOMS_TO_B", 3)],
                           [f"R0 [angstrom] {R0_ANGSTROM}", f"NN {NN}", f"ND {ND}",
                            f"R0_B [angstrom] {R0_ANGSTROM}", f"NN_B {NN}", f"ND_B {ND}"]),
    "DISTANCE_POINT_PLANE": ("DISTANCE_POINT_PLANE", [("ATOMS_PLANE", 3), ("ATOM_POINT", 1)], []),
    "ANGLE_PLANE_PLANE": ("ANGLE_PLANE_PLANE", [("PLANE1", 3), ("PLANE2", 3)], []),
    "BOND_ROTATION": ("BOND_ROTATION", [("P1_BOND1", 1), ("P2_BOND1", 1), ("P1_BOND2", 1), ("P2_BOND2", 1)], []),
    "DISTANCE_FUNCTION": ("DISTANCE_FUNCTION", [("ATOMS", 4)], ["COEFFICIENT -1.0"]),
    "QPARM": ("QPARM", [("ATOMS_FROM", 2), ("ATOMS_TO", 4)],
              [f"RCUT [angstrom] {QPARM_RCUT}", f"RSTART [angstrom] {QPARM_RSTART}", f"L {QPARM_L}"]),
    "POPULATION": ("POPULATION", [("ATOMS_FROM", 2), ("ATOMS_TO", 3)],
                   [f"R0 {POPULATION_R0_BOHR}", f"NN {NN}", f"ND {ND}", f"N0 {POPULATION_N0}",
                    f"SIGMA {POPULATION_SIGMA}"]),
    "GYRATION_RADIUS": ("GYRATION_RADIUS", [("ATOMS", 4)], []),
    "XYZ_DIAG": ("XYZ_DIAG", [("ATOM", 1)], []),
    "XYZ_DIAG_ABSOLUTE": ("XYZ_DIAG", [("ATOM", 1)], ["COMPONENT Y", "ABSOLUTE_POSITION", "PBC F"]),
    "XYZ_OUTERDIAG": ("XYZ_OUTERDIAG", [("ATOMS", 2)], ["COMPONENT_A X", "COMPONENT_B Y"]),
    "CONDITIONED_DISTANCE": ("CONDITIONED_DISTANCE", [("ATOMS_DISTANCE", 1), ("ATOMS_FROM", 2), ("ATOMS_TO", 3)],
                             [f"R0 [angstrom] {R0_ANGSTROM}", f"NN {NN}", f"ND {ND}",
                              f"LAMBDA {CONDITIONED_LAMBDA}"]),
    "RING_PUCKERING": ("RING_PUCKERING", [("ATOMS", 5)], ["COORDINATE 0"]),
}


def sub(a, b):
    """a - b with the minimum-image convention of the cubic box (all vectors in bohr)."""
    box = BOX_ANGSTROM / BOHR_IN_ANGSTROM
    return [x - y - box * round((x - y) / box) for x, y in zip(a, b)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def norm(a):
    return math.sqrt(dot(a, a))


def angle_between(a, b):
    return math.acos(max(-1.0, min(1.0, dot(a, b) / (norm(a) * norm(b)))))


def switching_function(r, r0, nn, nd):
    """(1 - (r/r0)^nn) / (1 - (r/r0)^nd)"""
    x = r / r0
    return (1.0 - x**nn) / (1.0 - x**nd)


def legendre_polynomial(l, x):
    p_previous, p = 1.0, x
    if l == 0:
        return p_previous
    for n in range(1, l):
        p_previous, p = p, ((2 * n + 1) * x * p - n * p_previous) / (n + 1)
    return p


def reference_value(type_name, roles, masses, roles_at_start):
    """Collective variable in atomic units (bohr, rad) from the positions (bohr) of its groups.
    roles: {role keyword: [position, ...]}, masses: {role keyword: [mass, ...]},
    roles_at_start: the same positions at MD step 0 (XYZ_DIAG and XYZ_OUTERDIAG are displacements)."""
    r0 = R0_ANGSTROM / BOHR_IN_ANGSTROM
    if type_name == "DISTANCE":
        a, b = roles["ATOMS"]
        return norm(sub(a, b))
    if type_name == "ANGLE":
        a, b, c = roles["ATOMS"]
        return angle_between(sub(a, b), sub(c, b))
    if type_name == "TORSION":
        a, b, c, d = roles["ATOMS"]
        ba, cb, dc = sub(b, a), sub(c, b), sub(d, c)
        t, u = cross(ba, cb), cross(cb, dc)
        angle = angle_between(t, u)
        return angle if dot(cb, cross(t, u)) >= 0.0 else -angle
    if type_name == "COORDINATION":
        total = sum(switching_function(norm(sub(i, j)), r0, NN, ND)
                    for i in roles["ATOMS_FROM"] for j in roles["ATOMS_TO"])
        return total / len(roles["ATOMS_FROM"])
    if type_name == "COORDINATION_CHAIN":
        total = 0.0
        for i in roles["ATOMS_FROM"]:
            for j in roles["ATOMS_TO"]:
                total += switching_function(norm(sub(i, j)), r0, NN, ND) * sum(
                    switching_function(norm(sub(j, k)), r0, NN, ND) for k in roles["ATOMS_TO_B"])
        return total / len(roles["ATOMS_FROM"])
    if type_name == "DISTANCE_POINT_PLANE":
        a, b, c = roles["ATOMS_PLANE"]
        (p,) = roles["ATOM_POINT"]
        normal = cross(sub(a, b), sub(c, b))
        centre = [(x + y + z) / 3.0 for x, y, z in zip(a, b, c)]
        return dot(sub(p, centre), normal) / norm(normal)
    if type_name == "ANGLE_PLANE_PLANE":
        a, b, c = roles["PLANE1"]
        d, e, f = roles["PLANE2"]
        return angle_between(cross(sub(a, b), sub(c, b)), cross(sub(d, e), sub(f, e)))
    if type_name == "BOND_ROTATION":
        return angle_between(sub(roles["P1_BOND1"][0], roles["P2_BOND1"][0]),
                             sub(roles["P1_BOND2"][0], roles["P2_BOND2"][0]))
    if type_name == "DISTANCE_FUNCTION":
        a, b, c, d = roles["ATOMS"]
        return norm(sub(a, b)) - norm(sub(c, d))
    if type_name == "QPARM":
        # Steinhardt parameter Q_l of every "from" group with smooth neighbour weights, then the average.
        # Sum over m of |q_lm|^2 written with the addition theorem of the spherical harmonics.
        rcut, rstart = QPARM_RCUT / BOHR_IN_ANGSTROM, QPARM_RSTART / BOHR_IN_ANGSTROM
        total = 0.0
        for i in roles["ATOMS_FROM"]:
            bonds = []
            for j in roles["ATOMS_TO"]:
                xij = [y - x for x, y in zip(i, j)]
                rij = norm(xij)
                if rij > rcut:
                    continue
                weight = 1.0 if rij < rstart else 1.0 / (1.0 + math.exp(
                    (rstart - rcut) / (rij - rcut) - (rstart - rcut) / (rstart - rij)))
                bonds.append((weight, [x / rij for x in xij]))
            double_sum = sum(w1 * w2 * legendre_polynomial(QPARM_L, max(-1.0, min(1.0, dot(u1, u2))))
                             for w1, u1 in bonds for w2, u2 in bonds)
            total += math.sqrt(double_sum) / sum(w for w, _ in bonds)
        return total / len(roles["ATOMS_FROM"])
    if type_name == "POPULATION":
        total = 0.0
        for i in roles["ATOMS_FROM"]:
            coordination = sum(switching_function(norm(sub(i, j)), POPULATION_R0_BOHR, NN, ND)
                               for j in roles["ATOMS_TO"])
            total += math.exp(-(coordination - POPULATION_N0)**2 / (2.0 * POPULATION_SIGMA**2)) / (
                math.sqrt(2.0 * math.pi) * POPULATION_SIGMA)
        return total
    if type_name == "GYRATION_RADIUS":
        points, m = roles["ATOMS"], masses["ATOMS"]
        centre = [sum(mi * p[k] for mi, p in zip(m, points)) / sum(m) for k in range(3)]
        return math.sqrt(sum(dot(sub(p, centre), sub(p, centre)) for p in points) / len(points))
    if type_name == "XYZ_DIAG":
        displacement = sub(roles["ATOM"][0], roles_at_start["ATOM"][0])
        return dot(displacement, displacement)
    if type_name == "XYZ_DIAG_ABSOLUTE":
        return roles["ATOM"][0][1]
    if type_name == "XYZ_OUTERDIAG":
        a, b = roles["ATOMS"]
        a0, b0 = roles_at_start["ATOMS"]
        return sub(a, a0)[0] * sub(b, b0)[1]
    if type_name == "CONDITIONED_DISTANCE":
        numerator = denominator = 0.0
        for j in roles["ATOMS_FROM"]:
            coordination = sum(switching_function(norm(sub(k, j)), r0, NN, ND) for k in roles["ATOMS_TO"])
            weight = math.exp(CONDITIONED_LAMBDA * coordination)
            denominator += weight
            numerator += weight * sum(norm(sub(j, i)) for i in roles["ATOMS_DISTANCE"])
        return numerator / denominator
    if type_name == "RING_PUCKERING":
        # total puckering amplitude of Cremer and Pople: root of the sum of the squared out-of-plane distances
        ring = roles["ATOMS"]
        n = len(ring)
        ring = [[x + y for x, y in zip(ring[0], sub(p, ring[0]))] for p in ring]
        centre = [sum(p[k] for p in ring) / n for k in range(3)]
        ring = [[x - y for x, y in zip(p, centre)] for p in ring]
        r_sin = [sum(p[k] * math.sin(2.0 * math.pi * j / n) for j, p in enumerate(ring)) for k in range(3)]
        r_cos = [sum(p[k] * math.cos(2.0 * math.pi * j / n) for j, p in enumerate(ring)) for k in range(3)]
        normal = cross(r_sin, r_cos)
        return math.sqrt(sum((dot(p, normal) / norm(normal))**2 for p in ring))
    raise ValueError(type_name)


def reference_value_of_case(case, coords_angstrom, coords_angstrom_at_start):
    """Reference value (atomic units) of the collective variable of one test case for given atom positions."""
    def positions(coords):
        return {role: [[x / BOHR_IN_ANGSTROM for x in slot_position(s, coords)] for s in slots]
                for role, slots in case["roles"].items()}
    masses = {role: [slot_mass(s) for s in slots] for role, slots in case["roles"].items()}
    return reference_value(case["type"], positions(coords_angstrom), masses, positions(coords_angstrom_at_start))


# ---------------------------------------------------------------------------------------------------
# test cases
# ---------------------------------------------------------------------------------------------------
def point_section(slot):
    if slot["type"] == "fix":
        xyz = " ".join(f"{x:.6f}" for x in slot["xyz"])
        return ["&POINT", "  TYPE FIX_POINT", f"  XYZ [angstrom] {xyz}", "&END POINT"]
    lines = ["&POINT", "  TYPE GEO_CENTER", "  ATOMS " + " ".join(str(a) for a in slot["atoms"])]
    if slot["weights"]:
        lines.append("  WEIGHTS " + " ".join(str(w) for w in slot["weights"]))
    return lines + ["&END POINT"]


def colvar_section(type_name, role_indices, point_slots, kinds=None):
    """Text of the &COLVAR section. role_indices: {role: [atom or point indices]}; point_slots: the &POINT
    sections in the order they are written; kinds: {role: kind name} replaces ATOMS_x by KINDS_x."""
    section, role_list, extra = TYPES[type_name]
    lines = []
    if type_name == "ANGLE_PLANE_PLANE":
        for role in ("PLANE1", "PLANE2"):
            lines += ["&PLANE", "  DEF_TYPE ATOMS", "  ATOMS " + " ".join(map(str, role_indices[role])), "&END PLANE"]
    else:
        for role, _ in role_list:
            if kinds and role in kinds:
                lines.append(f"{role.replace('ATOMS', 'KINDS')} {kinds[role]}")
            elif role in role_indices:
                lines.append(f"{role} " + " ".join(map(str, role_indices[role])))
    lines += extra
    for slot in point_slots:
        lines += point_section(slot)
    body = "\n".join("        " + line for line in lines)
    return f"    &COLVAR\n      &{section}\n{body}\n      &END {section}\n    &END COLVAR\n"


def standard_cases():
    cases = []
    for type_name, (_, role_list, _) in TYPES.items():
        n_slots = sum(n for _, n in role_list)
        for config in ("atoms", "atoms_other_numbers", "geo_in_order", "fix_in_order", "geo_reordered",
                       "fix_reordered"):
            if config == "atoms":
                slots = [atom_slot(i + 1) for i in range(n_slots)]
            elif config == "atoms_other_numbers":
                slots = [atom_slot(i) for i in ATOMS_OTHER_NUMBERS[:n_slots]]
            else:
                slots = [dict(s) for s in GEO_SLOTS[:n_slots]]
                if config.startswith("fix"):
                    slots[0] = dict(FIX_SLOT)
            # groups in the order the collective variable lists them
            roles, role_indices, k = {}, {}, 0
            for role, n in role_list:
                roles[role] = slots[k:k + n]
                if config.startswith("atoms"):
                    role_indices[role] = [s["atom"] for s in roles[role]]
                elif config.endswith("in_order"):
                    role_indices[role] = list(range(k + 1, k + n + 1))
                else:  # &POINT sections written in the opposite order
                    role_indices[role] = [n_slots - i for i in range(k, k + n)]
                k += n
            if config.startswith("atoms"):
                point_slots = []
            elif config.endswith("in_order"):
                point_slots = slots
            else:
                point_slots = slots[::-1]
            cases.append({"name": f"{type_name}__{config}", "type": type_name, "config": config, "roles": roles,
                          "colvar": colvar_section(type_name, role_indices, point_slots)})
    return cases


def special_cases():
    ar = [atom_slot(i) for i in range(1, 7)]
    ne = [atom_slot(i) for i in range(7, 13)]
    g = [dict(s) for s in GEO_SLOTS]
    fix = dict(FIX_SLOT)
    cases = []

    def add(type_name, config, roles, role_indices, point_slots, kinds=None):
        cases.append({"name": f"{type_name}__{config}", "type": type_name, "config": config, "roles": roles,
                      "colvar": colvar_section(type_name, role_indices, point_slots, kinds)})

    # issue 4125, input file 1: coordination number of a fixed point with all atoms of one kind
    add("COORDINATION", "fix_point_and_kinds_to", {"ATOMS_FROM": [fix], "ATOMS_TO": ne},
        {"ATOMS_FROM": [1]}, [fix], {"ATOMS_TO": "Ne"})
    add("COORDINATION", "kinds_from_and_geo_points_to", {"ATOMS_FROM": ar, "ATOMS_TO": [g[5], g[2]]},
        {"ATOMS_TO": [1, 2]}, [g[5], g[2]], {"ATOMS_FROM": "Ar"})
    add("POPULATION", "fix_point_and_kinds_to", {"ATOMS_FROM": [fix], "ATOMS_TO": ne},
        {"ATOMS_FROM": [1]}, [fix], {"ATOMS_TO": "Ne"})
    add("CONDITIONED_DISTANCE", "fix_point_and_kinds", {"ATOMS_DISTANCE": [fix], "ATOMS_FROM": ar, "ATOMS_TO": ne},
        {"ATOMS_DISTANCE": [1]}, [fix], {"ATOMS_FROM": "Ar", "ATOMS_TO": "Ne"})
    add("GYRATION_RADIUS", "unused_point_and_kinds", {"ATOMS": ne}, {}, [g[0]], {"ATOMS": "Ne"})
    # difference of two distances that share one point (the usual proton-transfer coordinate)
    add("DISTANCE_FUNCTION", "geo_point_used_twice", {"ATOMS": [g[0], g[1], g[1], g[2]]},
        {"ATOMS": [1, 2, 2, 3]}, g[:3])
    # added after the review of the fix (22 Dec 2026): KINDS_TO_B as the only KINDS keyword
    add("COORDINATION_CHAIN", "atoms_and_kinds_to_b",
        {"ATOMS_FROM": [ar[0]], "ATOMS_TO": [ar[1], ar[2]], "ATOMS_TO_B": ne},
        {"ATOMS_FROM": [1], "ATOMS_TO": [2, 3]}, [], {"ATOMS_TO_B": "Ne"})
    add("COORDINATION_CHAIN", "geo_points_and_kinds_to_b",
        {"ATOMS_FROM": [g[0]], "ATOMS_TO": [g[1], g[2]], "ATOMS_TO_B": ne},
        {"ATOMS_FROM": [1], "ATOMS_TO": [2, 3]}, g[:3], {"ATOMS_TO_B": "Ne"})
    # added after the review of the fix: the restraint is put on every molecule of molecule kind 1 instead of on
    # the whole system. For this the atoms get molecule names in &COORD (Ar: A, Ne: B), which makes the six Ar
    # atoms six molecules of one molecule kind; every molecule starts at its own position
    add("XYZ_DIAG", "atoms_restraint_on_every_molecule", {"ATOM": [ar[0]]}, {"ATOM": [1]}, [])
    cases[-1]["restrained_molecules"] = len(ar)
    return cases


INPUT_HEAD = """&GLOBAL
  PROJECT {project}
  RUN_TYPE {run_type}
  PRINT_LEVEL LOW
&END GLOBAL
"""

MOLECULE_NAME_OF_KIND = {"Ar": "A", "Ne": "B"}

DEBUG_SECTIONS = """
&DEBUG
  DEBUG_STRESS_TENSOR F
  DX 1.0E-4
  STOP_ON_MISMATCH F
&END DEBUG

&MOTION
  &CONSTRAINT
    &COLLECTIVE
      COLVAR 1
      {restrained_part}
      TARGET {target:.10f}
      &RESTRAINT
        K {k}
      &END RESTRAINT
    &END COLLECTIVE
  &END CONSTRAINT
&END MOTION
"""

MD_SECTIONS = """
&MOTION
  &FREE_ENERGY
    &METADYN
      DO_HILLS T
      NT_HILLS 2
      WW 1.0E-3
      &METAVAR
        COLVAR 1
        SCALE 0.2
      &END METAVAR
      &PRINT
        &COLVAR
          COMMON_ITERATION_LEVELS 3
          &EACH
            MD 1
          &END EACH
        &END COLVAR
      &END PRINT
    &END METADYN
  &END FREE_ENERGY
  &MD
    ENSEMBLE NVE
    STEPS {steps}
    TEMPERATURE 300
    TIMESTEP 1.0
  &END MD
  &PRINT
    &TRAJECTORY
    &END TRAJECTORY
  &END PRINT
&END MOTION
"""

FORCE_EVAL = """
&FORCE_EVAL
  METHOD FIST
  &MM
    &FORCEFIELD
      &NONBONDED
        &LENNARD-JONES
          ATOMS Ar Ar
          EPSILON [K_e] 20.0
          RCUT [angstrom] 6.0
          SIGMA [angstrom] 2.8
        &END LENNARD-JONES
        &LENNARD-JONES
          ATOMS Ar Ne
          EPSILON [K_e] 20.0
          RCUT [angstrom] 6.0
          SIGMA [angstrom] 2.8
        &END LENNARD-JONES
        &LENNARD-JONES
          ATOMS Ne Ne
          EPSILON [K_e] 20.0
          RCUT [angstrom] 6.0
          SIGMA [angstrom] 2.8
        &END LENNARD-JONES
      &END NONBONDED
      &CHARGE
        ATOM Ar
        CHARGE 0.0
      &END CHARGE
      &CHARGE
        ATOM Ne
        CHARGE 0.0
      &END CHARGE
    &END FORCEFIELD
    &POISSON
      &EWALD
        EWALD_TYPE NONE
      &END EWALD
    &END POISSON
  &END MM
  &SUBSYS
    &CELL
      ABC {box} {box} {box}
    &END CELL
{colvar}    &COORD
{coord}
    &END COORD
    &TOPOLOGY
      CONNECTIVITY {connectivity}
    &END TOPOLOGY
  &END SUBSYS
&END FORCE_EVAL
"""


def main():
    coords = start_coordinates()
    coord_text = "\n".join(f"      {kind} {x:.3f} {y:.3f} {z:.3f}" for kind, (x, y, z) in zip(KINDS, coords))
    coord_with_molecule_names = "\n".join(f"{line} {MOLECULE_NAME_OF_KIND[kind]}"
                                          for line, kind in zip(coord_text.splitlines(), KINDS))
    cases = standard_cases() + special_cases()
    for case in cases:
        case["reference_value_at_start"] = reference_value_of_case(case, coords, coords)
        case["restraint_target"] = case["reference_value_at_start"] + TARGET_MINUS_VALUE
        case["md_steps"] = MD_STEPS_OF_TYPE.get(case["type"], MD_STEPS)
        folder = os.path.join(HERE, "inputs", case["name"])
        os.makedirs(folder, exist_ok=True)
        if "restrained_molecules" in case:
            force_eval = FORCE_EVAL.format(box=BOX_ANGSTROM, colvar=case["colvar"], coord=coord_with_molecule_names,
                                           connectivity="GENERATE")
        else:
            force_eval = FORCE_EVAL.format(box=BOX_ANGSTROM, colvar=case["colvar"], coord=coord_text,
                                           connectivity="OFF")
        with open(os.path.join(folder, "debug.inp"), "w") as handle:
            handle.write(INPUT_HEAD.format(project="debug", run_type="DEBUG")
                         + DEBUG_SECTIONS.format(
                             restrained_part="MOLECULE 1" if "restrained_molecules" in case else "INTERMOLECULAR",
                             target=case["restraint_target"], k=RESTRAINT_K) + force_eval)
        with open(os.path.join(folder, "md.inp"), "w") as handle:
            handle.write(INPUT_HEAD.format(project="md", run_type="MD")
                         + MD_SECTIONS.format(steps=case["md_steps"]) + force_eval)
    with open(os.path.join(HERE, "cases.json"), "w") as handle:
        json.dump({"start_coordinates_angstrom": coords, "cases": cases}, handle, indent=1)
    print(f"{len(cases)} cases written")


if __name__ == "__main__":
    main()
