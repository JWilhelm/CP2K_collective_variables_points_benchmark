#!/usr/bin/env python3
"""Reads all outputs of the benchmark and writes table_all_cases.md.

For every test case, CP2K build and number of MPI ranks three numbers are checked:
  1. value on the restraint route: restraint energy = E(debug.inp) - E(md.inp, step 0); the target of the
     restraint is the hand-computed value + 0.5, so the energy must be K * 0.25 = 0.025 Hartree;
  2. forces on the restraint route: largest difference between analytic forces and finite differences of
     the energy (table of RUN_TYPE DEBUG);
  3. value on the metadynamics route: largest difference between the value CP2K prints at the MD frames
     and the value computed here by hand from the coordinates CP2K prints for these frames.
A case is right when both runs end normally and all three numbers are below their tolerance.
Usage: python3 make_table.py   (reads the archives outputs_<build>.tar.xz listed in BUILDS)
"""
import json
import os
import re
import tarfile
import tempfile

from make_inputs import RESTRAINT_K, TARGET_MINUS_VALUE, reference_value_of_case

HERE = os.path.dirname(os.path.abspath(__file__))
EXPECTED_RESTRAINT_ENERGY = RESTRAINT_K * TARGET_MINUS_VALUE**2
TOLERANCE_RESTRAINT_ENERGY = 1.0e-6  # Hartree
TOLERANCE_FORCE = 1.0e-6  # Hartree/bohr, analytic force against finite differences
TOLERANCE_VALUE = 1.5e-5  # atomic units; CP2K prints the collective variable with five decimals
# Types with a &POINT section that are part of the test set but were not run; they count as not right.
TYPES_NOT_RUN = {
    "WC": "not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K",
    "HBP": "not run: needs the Wannier centres of a Quickstep run and has no derivative in CP2K",
}
CONFIGURATIONS = ["atoms", "atoms_other_numbers", "geo_in_order", "fix_in_order", "geo_reordered", "fix_reordered"]


def how_the_run_ended(folder, run):
    """'ok' or a short description of the crash or abort."""
    try:
        with open(os.path.join(folder, f"{run}_stdout_stderr.txt")) as handle:
            text = handle.read()
    except FileNotFoundError:
        return "not run"
    if text.rstrip().endswith("exit code 0"):
        return "ok"
    signal = re.search(r"exited on\s+signal (\d+) \(([^)]*)\)", text)
    if signal:
        return f"crash, signal {signal.group(1)} ({signal.group(2)}), no message in the output file"
    out = ""
    if os.path.exists(os.path.join(folder, f"{run}.out")):
        with open(os.path.join(folder, f"{run}.out")) as handle:
            out = handle.read()
    abort = re.search(r"\[ABORT\](.*?)\*{10}", out + text, re.S)
    if abort:
        lines = [re.sub(r"^(\\___/|O/\||/\| \||/ \\|\|)\s+", "", l.strip(" *")).strip() for l in abort.group(1).splitlines()]
        message = " ".join(l for l in lines if l and set(l) - set("_/\\ |O"))
        return "abort: " + re.sub(r"\s+", " ", message)[:200]
    return "stopped: " + (text.strip().splitlines() or ["run not finished"])[-1][:80]


def read_debug(folder):
    """First total energy and largest |analytic - numerical| force of debug.out."""
    energy, largest = None, None
    with open(os.path.join(folder, "debug.out")) as handle:
        for line in handle:
            if energy is None and line.startswith(" ENERGY| Total FORCE_EVAL"):
                energy = float(line.split()[-1])
            match = re.match(r" DEBUG\|\s+\d+\s+[xyz]\s+(\S+)\s+(\S+)\s+(\S+)", line)
            if match:
                largest = max(largest or 0.0, abs(float(match.group(2)) - float(match.group(1))))
    return energy, largest


def read_md(folder, case, n_atoms):
    """Potential energy at step 0 and largest |printed - hand-computed| collective variable over the frames."""
    with open(os.path.join(folder, "md-pos-1.xyz")) as handle:
        lines = handle.read().splitlines()
    frames, energy_at_start = [], None
    for start in range(0, len(lines), n_atoms + 2):
        if energy_at_start is None:
            energy_at_start = float(lines[start + 1].split("E =")[1])
        frames.append([[float(x) for x in line.split()[1:4]] for line in lines[start + 2:start + 2 + n_atoms]])
    with open(os.path.join(folder, "md-COLVAR.metadynLog")) as handle:
        printed = [float(line.split()[1]) for line in handle if line.strip()]
    if len(frames) != case["md_steps"] + 1 or len(printed) != case["md_steps"] + 1:
        return energy_at_start, None
    largest = max(abs(value - reference_value_of_case(case, frame, frames[0]))
                  for value, frame in zip(printed, frames))
    return energy_at_start, largest


def check_case(folder, case, n_atoms):
    result = {"debug": how_the_run_ended(folder, "debug"), "md": how_the_run_ended(folder, "md"),
              "restraint_energy": None, "force_difference": None, "value_difference": None}
    energy_debug = energy_md = None
    if result["debug"] == "ok":
        energy_debug, result["force_difference"] = read_debug(folder)
    if result["md"] == "ok":
        energy_md, result["value_difference"] = read_md(folder, case, n_atoms)
    if energy_debug is not None and energy_md is not None:
        result["restraint_energy"] = energy_debug - energy_md
    result["right"] = (result["debug"] == "ok" and result["md"] == "ok"
                       and result["restraint_energy"] is not None
                       and abs(result["restraint_energy"] - case.get("restrained_molecules", 1)
                               * EXPECTED_RESTRAINT_ENERGY) < TOLERANCE_RESTRAINT_ENERGY
                       and result["force_difference"] is not None and result["force_difference"] < TOLERANCE_FORCE
                       and result["value_difference"] is not None and result["value_difference"] < TOLERANCE_VALUE)
    return result


def cell(result):
    def number(x, fmt):
        return "-" if x is None else format(x, fmt)
    ended = "ok" if result["debug"] == "ok" and result["md"] == "ok" else "; ".join(
        f"{run}.inp: {result[run]}" for run in ("debug", "md") if result[run] != "ok")
    return (f"{'right' if result['right'] else 'WRONG'} | {number(result['restraint_energy'], '.6f')} | "
            f"{number(result['force_difference'], '.1e')} | {number(result['value_difference'], '.1e')} | {ended}")


# Archive of the outputs of every CP2K build and its column title. Parts A and E are two separate pull requests.
BUILDS = {
    "outputs_current_master": "the current CP2K master",
    "outputs_part_A": "part A",
    "outputs_part_B": "part B",
    "outputs_part_C": "part C",
    "outputs_part_D": "part D",
    "outputs_part_E": "part E",
    "outputs_parts_A_and_E": "parts A and E",
    "outputs_parts_A_to_E": "parts A to E",
    "outputs_part_D_only_N0_and_SIGMA_copied": "part D without the change of the derivative",
}
MASTER = "outputs_current_master"
# Builds that are the current CP2K master plus one pull request or plus several; the first build of this list
# with which a test case is right names its part.
PART_OF_BUILD = {"outputs_part_A": "A", "outputs_part_B": "B", "outputs_part_C": "C", "outputs_part_D": "D",
                 "outputs_part_E": "E", "outputs_parts_A_and_E": "A and E together",
                 "outputs_parts_A_to_E": "only parts A to E together"}


def part_that_makes_the_case_right(right_with):
    """Names the pull request (part) that makes a test case right, from the verdicts of all builds."""
    if right_with[MASTER]:
        return "-"
    for build, part in PART_OF_BUILD.items():
        if right_with[build]:
            return part
    return "not fixed"


def main():
    with open(os.path.join(HERE, "cases.json")) as handle:
        data = json.load(handle)
    n_atoms = len(data["start_coordinates_angstrom"])
    not_run = [f"{type_name}__{configuration}" for type_name in TYPES_NOT_RUN for configuration in CONFIGURATIONS]
    n_all = len(data["cases"]) + len(not_run)

    results = {}
    with tempfile.TemporaryDirectory() as unpacked:
        for build in BUILDS:
            with tarfile.open(os.path.join(HERE, build + ".tar.xz")) as archive:
                archive.extractall(unpacked)
            results[build] = {case["name"]: {ranks: check_case(os.path.join(unpacked, build, case["name"], f"np{ranks}"),
                                                                case, n_atoms) for ranks in (1, 2)}
                              for case in data["cases"]}
    right = {case["name"]: {build: all(results[build][case["name"]][ranks]["right"] for ranks in (1, 2))
                            for build in BUILDS} for case in data["cases"]}
    part = {name: part_that_makes_the_case_right(right[name]) for name in right}

    lines = ["# Collective variables: table of all test cases", "",
             "A test case counts as right only if it is right with 1 and with 2 MPI ranks. Parts A to E are five "
             "separate pull requests: \"part A\" is the current CP2K master plus part A, \"parts A and E\" the "
             "current CP2K master plus both, \"parts A to E\" the current CP2K master plus all five. \"Part D "
             "without the change of the derivative\" is not a pull request: it shows the forces of POPULATION once "
             "the restraint no longer gives NaN. The column \"part\" names the pull request that makes the test "
             "case right (\"only parts A to E together\": right with all five, with no single part and not with "
             "parts A and E alone).", "",
             "## Summary", ""]
    n_summary = len(lines)
    for build, title in BUILDS.items():
        n_right = sum(right[name][build] for name in right)
        worse = [name for name in right if right[name][MASTER] and not right[name][build]]
        lines.append(f"- {title}: right in {n_right} of {n_all} test cases; right with the current CP2K master "
                     f"and wrong with this build: {', '.join(worse) if worse else 'none'}.")
    for name in list(PART_OF_BUILD.values()) + ["not fixed"]:
        n_cases = sum(1 for value in part.values() if value == name)
        label = ("wrong with all builds" if name == "not fixed"
                 else f"made right by {'part ' if len(name) == 1 else ''}\"{name}\"")
        lines.append(f"- {label}: {n_cases} test case{'s' if n_cases != 1 else ''}"
                     + (f" (and {len(not_run)} not run)" if name == "not fixed" else "") + ".")
    summary = lines[n_summary:]
    lines += ["", "## Verdict of every build", "",
              "| test case | part | " + " | ".join(BUILDS.values()) + " |", "|---|---|" + "---|" * len(BUILDS)]
    for case in data["cases"]:
        name = case["name"]
        lines.append(f"| {name} | {part[name]} | "
                     + " | ".join("right" if right[name][build] else "WRONG" for build in BUILDS) + " |")
    for name in not_run:
        lines.append(f"| {name} | not run | " + " | ".join(["NOT RUN"] * len(BUILDS)) + " |")
    lines += ["", "## Numbers of every run", "",
              f"Columns: verdict | restraint energy in Hartree (must be {EXPECTED_RESTRAINT_ENERGY}; "
              f"6 x {EXPECTED_RESTRAINT_ENERGY} in the test case with a restraint on each of six molecules) | "
              "largest difference between analytic force and finite difference in Hartree/bohr "
              f"(tolerance {TOLERANCE_FORCE:.0e}) | largest difference between the printed value of the collective "
              "variable and the hand-computed value over the MD frames in atomic units (tolerance "
              f"{TOLERANCE_VALUE:.1e}) | how the runs ended.", ""]
    for build, title in BUILDS.items():
        lines += [f"### {title} (`{build}.tar.xz`)", "",
                  "| test case | part | MPI ranks | verdict | restraint energy | force difference | value difference | runs |",
                  "|---|---|---|---|---|---|---|---|"]
        for case in data["cases"]:
            for ranks in (1, 2):
                lines.append(f"| {case['name']} | {part[case['name']]} | {ranks} | "
                             f"{cell(results[build][case['name']][ranks])} |")
        for type_name, reason in TYPES_NOT_RUN.items():
            for configuration in CONFIGURATIONS:
                lines.append(f"| {type_name}__{configuration} | not run | - | NOT RUN | - | - | - | {reason} |")
        lines.append("")
    with open(os.path.join(HERE, "table_all_cases.md"), "w") as handle:
        handle.write("\n".join(lines) + "\n")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
