# arras-energy/arras-residential — package design (draft 2)

Status: decisions 15.1 to 15.14 agreed for the `residential` package in
`arras-energy/arras` (#68), 2026-11-27/28, and moved here with the package
(arras-energy/arras#97); package decisions (group 1) recorded 2026-11-28.
1.2 and 1.3 edited for `arras` decision 1.17 rescinded: `arras-climate` is a dependency (arras-energy/arras#132), 2026-12-03.

## Purpose

`arras-residential` is the gridlabd `residential` module for the `arras`
engine of Arras Energy (HiPAS GridLAB-D), as a distribution of its own. It
provides the top-level package `residential`, which registers the 19
classes of gridlabd's `module/residential` (`residential_enduse`,
`appliance`, `house`, `waterheater`, `lights`, `refrigerator`,
`clotheswasher`, `dishwasher`, `occupantload`, `plugload`, `microwave`,
`range`, `freezer`, `dryer`, `evcharger`, `ZIPload`, `thermal_storage`,
`evcharger_det`, `rbsa`), the enduse internal item, and the
`residential::` globals when a model loads the module
(`module residential;`), and gives their objects the behavior of
gridlabd's module in `arras.runner.Runner` simulations: homes modeled with
the equivalent thermal parameter (ETP) model, their HVAC systems,
thermostats, and panels, the enduse loads on the panel circuits, and RBSA
building loads on meters, coupled to `powerflow` (`arras-powerflow`)
triplex meters and to the weather of `arras-climate`'s `climate` objects.

Excluded: the `arras` engine itself (models, classes, units, folders, the
runner), which is in
[arras-energy/arras](https://github.com/arras-energy/arras), with the
property value helpers (`arras._values`, `arras` decision 1.18) and the
core helpers (`arras._core`, `arras` decision 1.16) that the other module
packages use too; `powerflow`'s side of the coupling with houses (the
`residential_nominal_current_X` properties of triplex nodes and the
current terms the solver adds for them, 15.5; `powerflow`, in
[arras-energy/arras-powerflow](https://github.com/arras-energy/arras-powerflow));
and the weather (`climate`, in
[arras-energy/arras-climate](https://github.com/arras-energy/arras-climate)).
Not modeled: loadshapes and schedules, and so implicit enduses and the
shaped modes of the enduse classes (#1, #2), the panel dump (#3), the
smart breaker method (#4), and deltamode (15.8).

Reference version: gridlabd `master` at 076e78a (2026-08-16). Every
"Differences from gridlabd" section in the module docstrings is stated
against that commit.

## Decisions settled

Decisions are numbered `MAJOR.MINOR`, as in `arras`. Group 15 keeps the
numbers it had in `arras/DESIGN.md`, so citations of "decision 15.5" in
the code and documentation of both repositories name the same decision;
group 1 holds the decisions about this distribution. Numbers are
permanent: a new decision takes the next minor number in its group, and a
reversed decision is edited in place with the date noted rather than
deleted. The package docstrings cite `arras` decisions as "`arras`
decision N".

### 1. Package

| # | Decision |
|---|---|
| 1.1 | The distribution `arras-residential`, in the repository `arras-energy/arras-residential`, holds the top-level package `residential` in `src/residential/` and registers it as the `arras.modules` entry point `residential = "residential:load"` (`arras` decisions 1.13, 1.14). It depends on `arras` only (`arras @ git+https://github.com/arras-energy/arras`, in `requirements.txt`); it uses no third-party package directly. Besides the public `arras` modules (`exceptions`, `exitcodes`, `folders`, `model`, `module`, `oclass`, `runner`), it imports two private ones that `arras` keeps for the module packages: `arras._core` (`gl_debug()`, `arras` decision 1.16) and `arras._values` (the property value helpers, `arras` decision 1.18). |
| 1.2 | `arras` installs the distribution when a model loads `residential` and no installed package provides it (`arras.model.install_module()`, `arras` decision 6.17); users may install it ahead of time with `pip`. Nothing in this package installs other packages. `arras` does not import this package. Houses couple to `powerflow` (`arras-powerflow`) through the model only: a house reads its parent `triplex_meter`'s or `triplex_node`'s voltages and service status and adds its panel loads to the node's `power_X`, `residential_nominal_current_X`, and `shunt_X` (15.5), so a change to that coupling goes with a change in `arras-powerflow`. The package does not import `powerflow`; `arras` installs it for the models that load it (`arras` decision 6.17), so `arras-powerflow` is not a dependency. The package imports `climate` (`arras-climate`) for models that have climate objects, so `arras-climate` is a dependency, listed in `requirements.txt`; `pip` and `arras` (`install_module()`, `arras` decision 6.17) install it with this package. (edited 2026-12-03: it was not a dependency under `arras` decision 1.17, rescinded by arras-energy/arras#132) The helpers this package shares with `arras`'s packages are in `arras` (1.1), so a change to them is made there. |
| 1.3 | Tests are fast and self-contained: no network, no credentials, no gridlabd install; the suite finishes in about a minute. The repository `conftest.py` turns `arras` module installs off. Coverage is reported but has no threshold. The README examples and the module docstring examples run as doctests. The ported autotests load `module assert;`, `module climate;`, `module powerflow;`, and `module tape;`, so `arras-assert`, `arras-climate`, `arras-powerflow`, and `arras-tape` are test dependencies; `arras-climate` is also a dependency, listed in `requirements.txt` (1.2, arras-energy/arras#132), and the others are not; CI installs them with `--no-deps` except `arras-powerflow`, which is installed with its dependencies (`numpy`, `scipy`, `arras-pypower`), which `arras` no longer provides (arras-energy/arras#131). (Edited 2026-12-03: `arras-powerflow` with its dependencies.) |
| 1.4 | Python 3.12 only (`requires-python = "== 3.12.*"`), as `arras`. CI pins `ubuntu-24.04` and Python 3.12, installs the package non-editable (with `arras` from its `main`), checks `MANIFEST.md`, runs pylint (informational) and the tests with coverage, and runs weekly as well, because `arras` changes without a push here. |
| 1.5 | Documentation is pdoc from the docstrings, published with the coverage report at https://arras-energy.github.io/arras-residential after Validation passes on `main`. The docstring style is `arras`'s (decision 1.7 there): Syntax, a spec-style Description, Examples with real output, Caveats, Differences from gridlabd, References. |
| 1.6 | Validation compares the package's results with three references that gridlabd produced (`src/residential/_validate/validate_reference.py`): the HVAC and meter energies that gridlabd's four HVAC autotests assert (the reference ETP results), within the autotests' tolerances (0.5%); the state of charge of the three `evcharger_det` autotests at every time of the gridlabd players they assert against, within the autotests' `within 0.01`; and the meter power of `test_rbsa` on each phase for every hour of gridlabd's output, within the 6 significant digits of gridlabd's recorders. The results are recorded in `src/residential/_validate/README.md`, and a test runs every case, so a value that moves outside its tolerance shows up as a test failure. There is no threshold other than these tolerances. |
| 1.7 | The package moved from `arras` (`src/residential/` at `arras` commit 916a114, 2026-11-28, arras-energy/arras#97) without its git history, which stays in `arras`. The code moved unchanged, except the citation of an `arras` decision in `_common.py`, which now names `arras`. The Yakima TMY3 weather file that the HVAC autotests read from `arras`'s `src/generators/_test/data/` is copied, unchanged, to `src/residential/_test/data/` (provenance in its `README.md`), and `conftest.py` and the autotest headers point to it; a README doctest test is added to `_test/test_residential_module.py`, and the validation and its test are new. The open `arras` issues specific to the package (arras-energy/arras#85 to #88) moved here as #1 to #4. |
| 1.8 | The data dictionary of the module's classes is generated, not written: `.github/datamodel.py` loads the module named by the `arras.modules` entry point into an empty `arras.model.Model` and writes `DATAMODEL.json` (the module globals and, for each class in registration order, its parent, Python class, summary from its module docstring, pass configuration, TRL, event handlers, and published properties with type, unit, keywords, access, flags, default, description, and, for `object` properties, the classes referred to) and `DATAMODEL.md` (Mermaid class diagrams: an overview of inheritance and references, then the classes with their properties, split by `GROUPS` when a diagram would exceed Mermaid's default 50,000-character limit). gridlabd does not publish the class an `object` property refers to, so `REFERENCES` in the script lists it for every `object` property (`module:class` for another module's class, an empty list for any object); the script fails when an `object` property has no entry, an entry names no `object` property, or a diagram is too large. A default under the user's home folder is written with `~`, so that the files do not depend on the machine that writes them. CI runs it with `--check`, which fails when either file differs from what the script writes, so a class change is merged with its data dictionary. Only `REFERENCES` and `GROUPS` are specific to a module; the rest of the script is the same in every module repository (arras-energy/arras-residential#7, from arras-energy/arras-module-template#1). |

### 15. The `residential` module

Inside this group, numbers of other groups are decisions of `arras` (or of
the distributions their groups moved to), as they were when the group was
written; they are written "`arras` decision N" (or "`arras-assert`
decision N", ...) below. No decision was changed by the move (1.7).

| # | Decision |
|---|----------|
| 15.1 | The package reproduces gridlabd's `module/residential` class by class. The first step (2026-11-27) had `residential_enduse`, `house` (gridlabd's `house_e`), and `ZIPload`; the second (2026-11-28) adds the other 16 classes, so all 19 are registered in gridlabd's order (`init.cpp`), `house` and `ZIPload` inheriting from `residential_enduse`, with the published names, types, units, keywords (reverse publication order, `arras-assert` decision 8.1), defaults, flags, access, descriptions, pass configurations, and readiness levels (the property tables were generated from the `gl_publish_variable()` calls of the C++ source and checked by hand), and the module globals in gridlabd's creation order (`residential::message_flags`, `init.cpp`, then the class constructors). One module per class, private helpers in `_common.py` and `_base.py`. |
| 15.2 | Enduses: gridlabd's `PT_enduse` properties are published as `enduse_publish()` does (the enduse property, then `energy`, `power`, `peak_demand`, `heatgain`, `cumulative_heatgain`, the fractions, `power_factor`, `constant_power`, `constant_current`, `constant_admittance`, `voltage_factor`, `breaker_amps`, `configuration`, prefixed `panel.` for the house panel). The core's per-step enduse update (`enduse_syncall()`, `PC_PRETOPDOWN`: energy and cumulative heat gain integrated, heat gain cleared when time advanced) is one `arras.module` internal item (`residential.enduse_syncall`), added once per process by `load()`, that updates every residential enduse of the running model. Loadshapes and schedules are not modeled by `arras`, so `shape` is published but unused, and implicit enduses (which are loadshape-driven) are refused: a house fails to initialize unless `residential::implicit_enduses` is `NONE`. |
| 15.3 | State: each object's published properties are read into Python attributes named as the C++ members at the start of each handler and the changed ones written back at the end (`residential._common.Members`); unpublished members (circuits, thermostat thresholds, rated capacities, the enduse `t_last`) live in the object's state. Properties gridlabd publishes at another member's address (`internal_gain`/`panel.heatgain`, `heat_cool_gain`/`Qh`/`heatgain`, `load_*_fraction`/`*_fraction`, `heat_fraction`/`heatgain_fraction`) are aliases: the one that changed since the last write wins, and before the first write the last one the model sets (else the last one listed, whose `PT_DEFAULT` gridlabd applies last). Values `create()` sets on inherited properties (`residential_enduse::create()`, `ZIPload::create()`) are applied at initialization to the properties the model does not set; `house_e::create()` does not call its parent's, so a house's `power_state` starts `OFF` (the published default) while a ZIP load's starts `UNKNOWN`. Each object keeps gridlabd's `obj->clock` (the time of its last bottom-up pass) for its `t0`. |
| 15.4 | The house's bottom-up handler runs gridlabd's `plc_house()` (the thermostat) and then `sync()`, returning the earlier result by magnitude, as `_object_sync()` does for classes with a PLC; presync advances the ETP solution and sets circuit voltage factors, postsync removes the panel loads from the parent meter. gridlabd's quirks in these functions are kept, including the sign flip of the dwell-time rounding (hard events become soft and soft hard), the absolute timestamp used as a duration when the thermostat cycle time has not elapsed, the AUX/HEAT swap of `thermostat_last_on_cycle_time`/`off_cycle_time`, integer division in the breaker trip probability (`1/tripsleft`), the `etp` solver's unsigned iteration counter, and the 2-N circuits reading `voltage_1N` (gridlabd's pointer arithmetic). |
| 15.5 | Coupling with `powerflow`: a house attaches to a parent `triplex_meter` or `triplex_node`, sets `house_present`, reads `voltage_12`, `voltage_1N`, `voltage_2N`, and `service_status`, and adds its panel loads to `power_X` (constant power), `residential_nominal_current_X` (constant current), and `shunt_X` (constant admittance) in sync, removing them in postsync, so the solver in the module sync sees them. `powerflow._module._add_loads()` now adds `residential_nominal_current_X` to the split-phase current terms, turned to the nominal angle so that the solution turns it with the full voltage angle, as gridlabd's NR does for `house_present` nodes. `triplex_node.service_status` keyword values are fixed to gridlabd's (`IN_SERVICE` 1, `OUT_OF_SERVICE` 0; the port had them reversed). |
| 15.6 | Random values (initial air temperature, sump level, window openings, breaker trips and reclose times) use a `random.Random` per object seeded by `randomseed` and the object id (as `line_sensor`, `arras-powerflow` decision 12.31), so the values differ from gridlabd's but runs are repeatable. |
| 15.7 | Fixed and listed (`arras` decision 1.4): a ZIP load without a house parent computes its load at a closed breaker and voltage factor 1 (gridlabd dereferences the missing circuit); `residential::default_line_voltage` and `default_line_current` are `char256` globals of the first element, and `default_solar` a `double` of the first of nine (no array or `complex` globals); `thermostat_control_warning` and `paneldump_resolution` are their own `double` values (gridlabd publishes them at the addresses of a `bool` and an `int64`); `include_solar_quadrant` keywords keep gridlabd's effective values (the `house_e.h` macros, 1 to 16). A house does not defer its initialization on its parent meter (parents are created and initialized first). |
| 15.8 | Not modeled: loadshapes (so implicit enduses, and the shaped modes of the enduse classes, which run unshaped), the panel dump, the smart breaker method `circuit`, curved and linear capacity curves (errors, as in gridlabd), the `FULL` motor model (a warning, as in gridlabd), and deltamode. Their globals and properties are published so that models that set them load. |
| 15.9 | Tests port gridlabd's `test_zipload_pow_en_hg` and the five `test_HVAC_*` autotests to `src/residential/_test/data/` with the changes in each file's header: IANA time zones (`PST8PDT`; `Etc/GMT-1` for `PST+0PDT` in summer), constant schedules as constants and the ZIP schedule as a player, 5-minute recorders for gridlabd's 1-second ones (the results are the same with 60-second steps), and the meter fed by a swing `triplex_node` through a 0.1 ft lossless triplex line (`powerflow` meters measure the links that feed them, `arras-powerflow` decision 12.19); the meter energy tolerances of the ZIP test are 0.01. arras makes no event at the in-service time of objects without synchronization handlers (the asserts), so the energies are checked by the tests at the stop time, against gridlabd's values and tolerances (0.5% of the reference ETP results). |
| 15.10 | The enduse classes (`appliance`, `waterheater`, `lights`, `refrigerator`, `clotheswasher`, `dishwasher`, `occupantload`, `plugload`, `microwave`, `range`, `freezer`, `dryer`, `evcharger`, `thermal_storage`, `evcharger_det`) are behavior classes deriving from `ResidentialEnduse`, each in its own module with the class's docstring (syntax, description, caveats, differences, references). `ResidentialEnduse.attach()` attaches an enduse to its house's panel (`House.attach_enduse()`, gridlabd's `attach_enduse_house_e()`), `circuit_voltage()` and `breaker_closed()` read its circuit; `CREATE` values may be callables of the object for random `create()` draws, and `create()` overrides make the draws in gridlabd's order and keep the values the model sets. Arrays of members (`coil_power[4]`, `pulse_interval[19]`) are members `NAME_INDEX`; struct members (`demand.home`, `CarInformation.Location`) are dotted. |
| 15.11 | gridlabd's experimental classes are ported with their defects, listed in each module's caveats rather than fixed: the freezer's sync always throws "dt = 0"; the dishwasher attaches to its house twice; the dishwasher's and dryer's events are never earlier than `TS_NEVER` and they update with the step before the last; the clothes washer's wash mode draw is an integer (always `NORMAL`); the range's cooktop forces 1.5 s steps and its stage keywords differ from its members; the refrigerator's default state (0) leaves it idle; the EV charger's demand profile reader does not restart the hour at a new block (the tables are kept as one array laid out as gridlabd's) and its day type is 1 on weekdays. Complex division by zero gives gridlabd's `NaN` parts (`_common.cdiv()`), and `SetPowerFactor()` is `_common.set_power_factor()`. |
| 15.12 | Classes that dereference a missing house circuit in gridlabd use 120 V (240 V for the range's element) and a closed breaker without one, and do not stall; listed (`arras` decision 1.4) in each module. |
| 15.13 | `rbsa` derives from `ResidentialClass` only (it is a `gld_object` in gridlabd). Its `filename` and `composition` method properties are applied at initialization, the file first (`arras` joins repeated method values with commas, `arras` decision 2.14); data files are read once per model (`ModuleState.rbsa_repository`, gridlabd's static repository), as are EV demand profiles. Its globals are created with the module's (`residential::default_nominal_voltage_A` to `_C` as `char256` text, no `complex` globals). It clears and adds to its parent meter's `power_X`, `current_X`, and `shunt_X` as gridlabd does. |
| 15.14 | Tests port gridlabd's `test_evcharger_det_m1`, `_m1_default`, and `_m1_minTS` autotests (the state of charge asserted hourly against gridlabd's players) with the time zone `America/Los_Angeles`, and `test_rbsa` (the meter's power each hour of the first week against gridlabd's output, in UTC hours, the meter fed by a swing node through a closed switch); the other enduse autotests use loadshapes or schedules and are not ported. Each class has behavior tests in `test_residential_enduses.py`. |

## Conventions inherited

From `arras` ([DESIGN.md](https://github.com/arras-energy/arras/blob/main/DESIGN.md),
"Conventions inherited"), and through it the Eudoxys package guidelines
([eudoxys/claude](https://github.com/eudoxys/claude), `skills/eudoxys-package`):

- `src/` layout with the tests in `src/residential/_test/` and their data
  in `src/residential/_test/data/`, each with a README (`arras` decision
  1.11);
- one module per class with one public class; private helpers start
  with `_`;
- behavior from class event handlers `python:residential.EVENT` (`arras`
  decisions 1.13, 2.6); messages through `Runner.current()`;
- exceptions derived from `arras.exceptions.ArrasException`
  (`ResidentialError`), arguments checked early;
- "Differences from gridlabd" numbered in each module docstring with the
  reference commit (`arras` decision 1.4);
- pinned runner and Python in CI; pylint informational; coverage
  informational;
- one concern per PR, each PR referencing an approved issue
  (`CONTRIBUTING.md`); every issue assigned (`assign-issues.yaml`).

Departures from the Eudoxys guidelines, as in `arras`: the `src/` layout,
the documentation at `arras-energy.github.io` rather than `eudoxys.com`,
and no `"eudoxys"` keyword (not a Eudoxys package; not installed with
`epm`).

## Module layout

```
src/residential/   gridlabd residential module (group 15), entry point residential:load
  __init__.py      package docs; load(model), classes(), enduse_syncall(t), init/precommit/presync/sync/postsync/commit(name,t)
  residential_enduse.py ResidentialEnduse: class residential_enduse (base of the enduses)
  house.py         House: class house (gridlabd house_e); e2solve()
  zipload.py       ZIPload: class ZIPload
  appliance.py     Appliance: class appliance
  waterheater.py   Waterheater: class waterheater
  lights.py        Lights: class lights
  refrigerator.py  Refrigerator: class refrigerator
  clotheswasher.py Clotheswasher: class clotheswasher
  dishwasher.py    Dishwasher: class dishwasher
  occupantload.py  Occupantload: class occupantload
  plugload.py      Plugload: class plugload
  microwave.py     Microwave: class microwave
  range.py         Range: class range
  freezer.py       Freezer: class freezer
  dryer.py         Dryer: class dryer
  evcharger.py     Evcharger: class evcharger
  thermal_storage.py ThermalStorage: class thermal_storage
  evcharger_det.py EvchargerDet: class evcharger_det
  rbsa.py          Rbsa: class rbsa
  _common.py       messages, state (Members, ModuleState), flags, enduse helpers; the value helpers of arras._values
  _base.py         ResidentialClass: registration
  _test/           pytest tests
    data/          gridlabd residential autotests ported to arras; gridlabd players and outputs; the Yakima TMY3 file
  _validate/       results compared with gridlabd's HVAC, EV charger, and RBSA references (1.6)
```

Dependencies on `arras` and the other module distributions:

```mermaid
graph LR
  residential --> arras.model
  residential --> arras.module
  residential --> arras.oclass
  residential --> arras.runner
  residential --> arras.folders
  residential --> arras.exceptions
  residential --> arras.exitcodes
  residential --> arras._core
  residential --> arras._values
  residential -.-> climate
```

`climate` (`arras-climate`), a dependency, is imported only for models
with climate objects (1.2). `powerflow` (`arras-powerflow`) and this package read and
write each other's objects through the model only (15.5).

## Contracts

| function | called by | does |
|---|---|---|
| `load(model)` | `arras.model.Model.load_module("residential")` (entry point) | loads the module in `Module.registry` with the enduse internal item (once per process); registers the 19 classes (once per process); creates the `residential::` globals in the model |
| `init`, `precommit`, `presync`, `sync`, `postsync`, `commit` `(name, t)` | the event handlers of the classes | the object behavior of each class (15.1); raise `ResidentialError` outside a run |
| `enduse_syncall(t)` | the enduse internal item (`arras.module.Module.internalsyncall()`) | integrates the energy and heat gain of every residential enduse (15.2) |
| `classes()` | users | the registered classes of module `residential`, in registration order |

## Data sources and method

| output | source |
|---|---|
| house air and mass temperatures, HVAC loads | the ETP model of gridlabd's `house_e` (15.4), with the weather of the first `climate` object, or `residential::default_outdoor_temperature` |
| enduse loads | each class's model (15.10), unshaped (15.8) |
| `evcharger` and `evcharger_det` schedules | demand profiles and NHTS files read by the classes |
| `rbsa` loads | RBSA load shape files and compositions (15.13) |
| circuit voltages | the parent triplex meter or node (15.5) |

The values are reproduced, not reconciled: the tests check gridlabd's
autotest assertions (15.9, 15.14) and the validation reports the
differences from gridlabd's references (1.6).

## Files and formats

| format | read | write | reference |
|---|---|---|---|
| EV demand profile | `residential.evcharger` (found with `arras.folders.findfile()`) | — | gridlabd `module/residential/evcharger.cpp` |
| NHTS vehicle data CSV | `residential.evcharger_det` (from the working folder) | — | gridlabd `module/residential/evcharger_det.cpp` |
| RBSA load shape CSV | `residential.rbsa` (once per model) | — | gridlabd `module/residential/rbsa.cpp` |

## Dependencies

| need | status |
|---|---|
| `arras` | ✔ `arras-energy/arras` `main` with arras-energy/arras#97 (no `residential` package or entry point in `arras`): public modules, `arras._core`, `arras._values` (1.1), and `Model.module_installer` (`arras` decision 6.17) for the tests |
| `arras-climate` | ✔ dependency (`requirements.txt`, 1.2): imported for models with climate objects; the ported autotests load `module climate;` (1.3) |
| `arras-powerflow` | at run time for models with `powerflow` objects, installed by `arras` on demand (1.2); test only otherwise: the ported autotests load `module powerflow;` (1.3) |
| `arras-assert`, `arras-tape` | test only: the ported autotests load `module assert;` and `module tape;` (1.3) |
| third-party packages | none directly |
| `gridlabd` install | not needed; gridlabd's players, outputs, and reference values are committed (15.9, 15.14) |

## Known issues to handle

- The package imports private `arras` modules (1.1); `arras` checks a
  change to them against this repository's tests by hand before merging
  it, and this repository's CI tests `arras` `main` and `arras-powerflow`
  `main` weekly.
- `powerflow` (`arras-powerflow`) and the houses share property names
  (15.5); renaming them on either side breaks the coupling, and only this
  repository's tests check it.
- The ported autotests are changed where `arras` needs it (IANA time
  zones, constant schedules, players for schedules, 5-minute recorders,
  a feeder line before the meter; 15.9, 15.14 and
  `src/residential/_test/data/README.md`).
- A swing meter measures 0 for its own loads
  (arras-energy/arras-powerflow#3), so the tests and examples feed the
  meter through a short lossless line.
- The Yakima TMY3 file is a copy of the one in `arras-climate`,
  `arras-commercial`, and `arras-generators` (1.7); update the copies
  together.

## Open questions

None at this time.
