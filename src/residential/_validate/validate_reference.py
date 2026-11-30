"""Values of the `residential` module against independent reference values

Three references (decision 1.6), all from gridlabd (master 076e78a):

1. HVAC energies: the house HVAC (or panel) energy and the meter energy
   that gridlabd's HVAC autotests assert (`test_HVAC_common_cool`,
   `test_HVAC_common_heat`, `test_HVAC_peak_cool`, `test_HVAC_peak_heat`),
   the reference ETP results, within the autotests' tolerances (0.5%).
2. EV state of charge: the `battery_SOC` of the `evcharger_det` objects
   of gridlabd's `test_evcharger_det_m1`, `_m1_default`, and `_m1_minTS`
   autotests at each time of the gridlabd players that the autotests
   assert against, within the autotests' `within 0.01`.
3. RBSA meter power: the power that gridlabd's `test_rbsa` meter
   measures on each phase each hour of the first week
   (`../_test/data/test_rbsa_meter.csv`), within the 6 significant
   digits that gridlabd's recorders write.

Run it from the repository root, with the package, `arras-assert`,
`arras-climate`, `arras-powerflow`, and `arras-tape` installed:

    python3 src/residential/_validate/validate_reference.py [CASE ...]

It prints a markdown table of the metrics of each case and exits with the
number of cases that have values outside the tolerance.
`../_test/test_validate_reference.py` runs every case and checks that
none has.
"""

import os
import re
import sys
import csv
import math
import cmath
import shutil
import tempfile

from arras.oclass import Class
from arras.module import Module
from arras.model import Model
from arras.runner import Runner
from arras._values import text_to_complex

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_test", "data")
"""The test data folder (ported autotests, gridlabd players and outputs)"""

HVAC = {
    # autotest: (house property, HVAC energy kWh, tolerance, meter energy Wh, tolerance)
    "test_HVAC_common_cool": ("energy", 10.541, 0.052705, 27543, 137.71),
    "test_HVAC_common_heat": ("panel.energy", 36.3181, 0.14889, 36318.1, 148.89),
    "test_HVAC_peak_cool": ("energy", 21.5043, 0.10911, 38505, 194.11),
    "test_HVAC_peak_heat": ("panel.energy", 61.9347, 0.30967, 61934.7, 309.67),
}
"""HVAC autotests: the energies and tolerances of gridlabd's asserts (the
reference ETP results)"""

EVCHARGER = {
    "test_evcharger_det_m1": "data_EV_det_output_m1.player",
    "test_evcharger_det_m1_default": "data_EV_det_output_m1_default.player",
    "test_evcharger_det_m1_minTS": "data_min_new_EV_det_output_m1.player",
}
"""`evcharger_det` autotests and the gridlabd player each asserts against"""

EV_TOLERANCE = 0.01
"""Tolerance of the state of charge (%): the autotests' `within 0.01`"""

RBSA = {"test_rbsa": "test_rbsa_meter.csv"}
"""The RBSA autotest and gridlabd's meter output for its first week"""

RBSA_COMPOSITIONS = ("Heating", "Cooling", "Ventilation", "WaterHeating",
    "Refrigeration", "InteriorLighting", "Miscellaneous", "Appliances")
"""The enduses of gridlabd's `test_rbsa`, each with the composition
`ZR:0.9;PR:0.1;PI:0.01`"""

RTOL = 1e-5
"""Relative tolerance of a recorded value (6 significant digits)"""

ATOL = 1e-9
"""Absolute tolerance of a recorded value"""

def cases() -> list[str]:
    """The names of every case"""
    return list(HVAC) + list(EVCHARGER) + list(RBSA)

def _model(glm:str) -> Model:
    """A model read from GLM text, in the current folder"""
    m = Model()
    m.read_glm(glm)
    return m

def run(folder:str, glm:str|None=None, file:str|None=None, recorders:list[dict]|None=None) -> Runner:
    """Run an autotest `file` (or the GLM text `glm`) in `folder`, with the
    test data copied there, after adding `recorders` (property values of
    recorder objects); module installs are turned off"""
    for name in os.listdir(DATA):
        if os.path.isfile(os.path.join(DATA, name)):
            shutil.copy(os.path.join(DATA, name), os.path.join(folder, name))
    cwd = os.getcwd()
    os.chdir(folder)
    Class.reset()
    Module.reset()
    installer, Model.module_installer = Model.module_installer, None
    try:
        if file:
            with open(file, encoding="utf-8") as fh:
                glm = fh.read()
        model = _model(glm)
        for recorder in recorders or []:
            model.add_object("recorder", **recorder)
        return Runner(model=model)
    finally:
        Model.module_installer = installer
        Class.reset()
        Module.reset()
        os.chdir(cwd)

def metrics(case:str, pairs:list[tuple[str,complex,complex]], tolerance) -> dict:
    """Error metrics of `(where, value, reference)` pairs; `tolerance(ref)`
    is the largest error accepted"""
    row = {"case": case, "values": len(pairs), "max_abs": 0.0, "at_abs": "",
        "max_rel": 0.0, "at_rel": "", "rms_rel": 0.0, "outside": 0}
    squares = []
    for where, value, ref in pairs:
        same = value == ref or (cmath.isnan(value) and cmath.isnan(ref)) # equal infinities, nan for nan
        err = 0.0 if same else abs(value - ref)
        if err > row["max_abs"]:
            row["max_abs"], row["at_abs"] = err, where
        if ref != 0:
            rel = err / abs(ref)
            squares.append(rel*rel)
            if rel > row["max_rel"]:
                row["max_rel"], row["at_rel"] = rel, where
        if not err <= tolerance(ref):
            row["outside"] += 1
    row["rms_rel"] = math.sqrt(sum(squares)/len(squares)) if squares else 0.0
    return row

def _failed(case:str, runner:Runner) -> None:
    """Raise when a run did not succeed"""
    if runner.returncode != 0:
        raise RuntimeError(f"{case} failed with exit code {runner.returncode}: {runner.stderr[-3:]}")

def hvac(case:str, folder:str) -> list[dict]:
    """Rows of the HVAC and meter energy errors of an HVAC autotest"""
    prop, energy, energy_tol, meter, meter_tol = HVAC[case]
    runner = run(folder, file=f"{case}.glm")
    _failed(case, runner)
    m = runner.model
    house = [x for x in m.objects if m.objects[x].oclass.name == "house"][0]
    value = text_to_complex(str(m.get_property(house, prop))).real
    measured = text_to_complex(str(m.get_property("meter", "measured_real_energy"))).real
    return [metrics(f"{case} {prop} (kWh)", [(house, value, energy)], lambda ref: energy_tol),
        metrics(f"{case} meter energy (Wh)", [("meter", measured, meter)], lambda ref: meter_tol)]

def _read_player(name:str) -> dict[str,float]:
    """The values of a player file, keyed on timestamp"""
    with open(os.path.join(DATA, name), encoding="utf-8") as fh:
        return {row[0].strip(): float(row[1]) for row in csv.reader(fh) if row and not row[0].startswith("#")}

def _read_recorder(path:str) -> list[list[str]]:
    """The rows of a recorder file, without its `#` and header lines"""
    with open(path, encoding="utf-8") as fh:
        return [row for row in csv.reader(fh) if row and not row[0].startswith("#") and row[0] != "timestamp"]

def evcharger(case:str, folder:str) -> list[dict]:
    """Row of the state of charge errors of an `evcharger_det` autotest at
    the times of its gridlabd player. The state of charge is recorded when
    it changes (a recorder with an interval would add events, which move
    the autotest's own asserts), so the value at a player time is the last
    one recorded at or before it; a player time before the first record
    counts as a value outside the tolerance. The times are compared as
    text, which orders them because the runs stay in one time zone
    abbreviation (PDT)."""
    with open(os.path.join(DATA, f"{case}.glm"), encoding="utf-8") as fh:
        text = fh.read()
    names = re.findall(r"object\s+evcharger_det\s*\{\s*name\s+(\w+)", text)
    parent = names[0] if names else None
    runner = run(folder, file=f"{case}.glm", recorders=[{"parent": parent, "property": "battery_SOC",
        "file": "soc.csv", "interval": -1}] if parent else None)
    _failed(case, runner)
    if not parent:
        evs = [x for x in runner.model.objects if runner.model.objects[x].oclass.name == "evcharger_det"]
        raise RuntimeError(f"{case}: the evcharger_det object has no name ({evs})")
    recorded = [(row[0].strip(), text_to_complex(row[1]).real) for row in _read_recorder(os.path.join(folder, "soc.csv"))]
    expected = _read_player(EVCHARGER[case])
    pairs = []
    for t, ref in expected.items():
        before = [value for when, value in recorded if when <= t]
        if before:
            pairs.append((t, before[-1], ref))
    row = metrics(f"{case} battery_SOC (%)", pairs, lambda ref: EV_TOLERANCE)
    row["outside"] += len(expected) - len(pairs)
    return [row]

def _polar(text:str) -> complex:
    """A recorded complex value, in polar (`+M+Ad`) or rectangular form"""
    match = re.fullmatch(r"([+-][\d.e+-]+?)([+-][\d.]+)d", text.strip())
    if match:
        return cmath.rect(float(match.group(1)), math.radians(float(match.group(2))))
    return text_to_complex(text)

def rbsa(case:str, folder:str) -> list[dict]:
    """Row of the meter power errors of the RBSA autotest, built as
    `../_test/test_residential_enduses.py` builds it (the meter fed by a
    swing node through a closed switch, the run in UTC hours for gridlabd's
    PST hours), through the last hour of gridlabd's output (the test stops
    an hour earlier); missing or extra rows count as values outside the
    tolerance"""
    compositions = "".join(f'composition "{e}:{{ZR:0.9;PR:0.1;PI:0.01}}";' for e in RBSA_COMPOSITIONS)
    glm = f"""clock {{ timezone "UTC"; starttime "2020-01-01 00:00:00"; stoptime "2020-01-08 00:00:00"; }}
module powerflow;
module tape;
module residential {{ implicit_enduses NONE; }}
object node {{ name src; phases ABCN; nominal_voltage 240 V; bustype SWING; }}
object switch {{ name sw; phases ABCN; from src; to test_meter; status CLOSED; }}
object meter {{ name test_meter; phases ABCN; nominal_voltage 240 V;
    object recorder {{ file "meter.csv"; interval 3600; property "measured_power_A,measured_power_B,measured_power_C"; }};
}}
object rbsa {{ name rb; parent test_meter; floor_area 10 ksf; filename "test_rbsa.csv"; {compositions} }}
"""
    runner = run(folder, glm=glm)
    _failed(case, runner)
    with open(os.path.join(DATA, RBSA[case]), encoding="utf-8") as fh:
        expected = list(csv.reader(fh))
    header, expected = expected[0], expected[1:]
    actual = _read_recorder(os.path.join(folder, "meter.csv"))
    pairs = []
    for row, (want, got) in enumerate(zip(expected, actual), 2):
        for col in (1, 2, 3):
            pairs.append((f"row {row} {header[col]}", _polar(got[col]), _polar(want[col])))
    result = metrics(f"{case} meter power (W)", pairs, lambda ref: ATOL + RTOL*abs(ref))
    result["outside"] += 3*abs(len(actual) - len(expected))
    return [result]

def validate(names:list[str]|None=None) -> list[dict]:
    """Metrics of the cases (all of them by default), each run in a new
    temporary folder"""
    rows = []
    for name in names or cases():
        with tempfile.TemporaryDirectory() as folder:
            if name in HVAC:
                rows.extend(hvac(name, folder))
            elif name in EVCHARGER:
                rows.extend(evcharger(name, folder))
            elif name in RBSA:
                rows.extend(rbsa(name, folder))
            else:
                raise ValueError(f"unknown case '{name}' (cases: {', '.join(cases())})")
    return rows

def table(rows:list[dict]) -> str:
    """Markdown table of the metrics"""
    lines = ["| Case | Values | Max abs error | at | Max rel error | at | RMS rel error | Outside tolerance |",
        "| ---- | -----: | ------------: | -- | ------------: | -- | ------------: | ----------------: |"]
    for row in rows:
        lines.append(f"| {row['case']} | {row['values']} | {row['max_abs']:.3g} | {row['at_abs'] or '-'} "
            f"| {row['max_rel']:.3g} | {row['at_rel'] or '-'} | {row['rms_rel']:.3g} | {row['outside']} |")
    return "\n".join(lines)

def main(args:list[str]) -> int:
    """Print the table of the cases named (all by default); returns the
    number of cases with values outside the tolerance"""
    rows = validate(args)
    print(table(rows))
    return sum(1 for row in rows if row["outside"])

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
