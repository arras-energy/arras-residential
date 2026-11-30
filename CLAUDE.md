# CLAUDE.md

Guidance for Claude when working in the `arras-energy/arras-residential`
repository. General package conventions are in the `eudoxys-package` skill
([eudoxys/claude](https://github.com/eudoxys/claude)) and in `arras`'s
`DESIGN.md`; this file records only what is specific to this package.

## What this is

The gridlabd `residential` module for the `arras` engine, as its own
distribution (`arras-residential`, top-level package `residential`,
`arras.modules` entry point `residential`). Python 3.12 only, alpha.
Input: models that load `module residential;` (with
`residential::implicit_enduses NONE`), with houses on `powerflow` triplex
meters, enduse loads on the houses, `rbsa` loads on meters, `climate`
weather, and the EV, NHTS, and RBSA data files their objects read;
output: house temperatures, HVAC and enduse loads, and panel energies in
the objects' properties at each time step of an `arras.runner.Runner`
simulation, the loads posted to the parent meters, and error and warning
lines. `arras` installs this package on demand when a model loads the
module (`arras` decision 6.17).

- Docs site: https://arras-energy.github.io/arras-residential (pdoc from docstrings)
- Maintainer: David P. Chassin
- No CLI; the `arras` command runs models that use the module.

## Where things are

- `MANIFEST.md`: map of every file, a task index, and what not to read.
  Read it first instead of listing folders.
- `DESIGN.md`: numbered decisions. Group 15 keeps its `arras` numbers
  (15.1 to 15.14), so "decision 15.5" in code means the same here and in
  `arras`. Group 1 is this distribution. Follow the decisions; ask before
  departing from one.

Depends on `arras` (`arras-energy/arras`): the public modules
`arras.model`, `module`, `oclass`, `runner`, `folders`, `exceptions`,
`exitcodes`, and two private ones kept for the module packages:
`arras._core` (`gl_debug()`) and `arras._values` (property value helpers).
Houses couple to `powerflow` (`arras-powerflow`,
`arras-energy/arras-powerflow`) through the model only; `arras` installs
it for the models that load it.

## Core conventions

- One module per class (`house.py`, `zipload.py`, ...), each with one
  public class whose `NAME` is the gridlabd class name; registration in
  `_base.py`; messages, state, flags, and enduse helpers in `_common.py`.
- `residential._common` imports the value helpers from `arras._values`;
  don't copy them here: `arras`'s other module packages use the same code.
- Behavior comes from the class event handlers `python:residential.EVENT`
  and the enduse internal item (`enduse_syncall()`, 15.2); module and
  object state is kept per model, not in the model.
- Each handler reads the object's published properties into attributes
  named as gridlabd's C++ members and writes back the changed ones
  (`_common.Members`, 15.3).
- Behavior is reproduced against gridlabd, defects of experimental
  classes included (15.11). A change in a value is a difference from
  gridlabd: list it in the module docstring's numbered "Differences from
  gridlabd", and re-run the validation.
- Errors raise `ResidentialError` (an `arras.exceptions.ArrasException`);
  error messages end the run with `RUNERR`.
- `powerflow` (`arras-powerflow`) adds `residential_nominal_current_X`
  to the split-phase current terms (15.5); keep the property names, or
  change `arras-powerflow` with them.

## Build, test, docs

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install --upgrade pip && pip install -e . pytest pytest-cov
pip install --no-deps "arras-assert @ git+https://github.com/arras-energy/arras-assert" \
    "arras-climate @ git+https://github.com/arras-energy/arras-climate" \
    "arras-powerflow @ git+https://github.com/arras-energy/arras-powerflow" \
    "arras-tape @ git+https://github.com/arras-energy/arras-tape"
pytest --cov
python3 src/residential/_validate/validate_reference.py
python3 .github/check_manifest.py
make docs
```

`pip install -e .` installs `arras` from its `main` unless one is installed;
install an `arras` working copy first (`pip install -e ../arras`) to test
against it. Tests take about a minute (most of it the HVAC autotests and
the validation), need no network, and turn `arras` module installs off
(`conftest.py`). The validation takes about 15 seconds and a test runs
it. CI installs non-editable and also runs weekly, because `arras` `main`
changes without a push here.

## Known rough edges (don't "fix" silently; mention or ask)

- Loadshapes and schedules are not modeled, so implicit enduses are
  refused (houses need `residential::implicit_enduses NONE`, #1) and the
  enduse classes run unshaped (#2); the panel dump (#3) and the smart
  breaker method `circuit` (#4) are published but do nothing.
- The experimental classes keep gridlabd's defects (15.11): the freezer
  fails its first update, the dishwasher attaches twice, the range's
  cooktop forces 1.5 s steps, and others listed in each module.
- Random draws use a generator per object (15.6), so values differ from
  gridlabd's while runs are repeatable.
- A swing meter measures 0 for its own loads
  (arras-energy/arras-powerflow#3): tests feed the meter through a 0.1 ft
  lossless triplex line (`_test/conftest.py` `FEEDER`).
- The ported autotests are changed for `arras` (IANA zones, constants for
  schedules, players, 5-minute recorders, the feeder line); the list is in
  `src/residential/_test/data/README.md`. The HVAC autotests' asserts are
  in service after the last `arras` event, so the tests check the
  energies at the stop time.
- `src/residential/_test/data/WA-Yakima_Air_Terminal.tmy3` is a copy of
  the file in `arras-climate` and in `arras`'s
  `src/generators/_test/data/`; update the copies together.

## Working rules

- Don't commit generated output (`docs/`, `htmlcov/`, `.coverage`, files
  the tests write).
- `src/residential/_test/data/` is curated: ported gridlabd autotests,
  gridlabd players and outputs, and data files, with the changes and
  provenance in its README.
- When a class, property, or output changes: update the module docstring
  and its example output, the package docstring, the README, `DESIGN.md`,
  and, if values move, the validation results in `_validate/README.md`.
- Update `MANIFEST.md` when adding, moving, or deleting files.
- A change that needs a change in `arras` (the value helpers,
  `arras._core`) goes to `arras` first, and one that needs a change in the
  `powerflow` coupling goes to `arras-powerflow` first; this repository's
  CI uses `arras` `main` and `arras-powerflow` `main`.
