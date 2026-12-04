Testing
-------

From the repository root:

	python3.12 -m venv .venv
	. .venv/bin/activate
	pip install -e . pytest pytest-cov
	pip install --no-deps "arras-assert @ git+https://github.com/arras-energy/arras-assert" \
	    "arras-climate @ git+https://github.com/arras-energy/arras-climate" \
	    "arras-tape @ git+https://github.com/arras-energy/arras-tape"
	pip install "arras-powerflow @ git+https://github.com/arras-energy/arras-powerflow"
	pytest --cov

The package must be installed (editable or not), because `Model` finds the
module through the `arras.modules` entry point in `pyproject.toml`. The
ported autotests load the `assert`, `climate`, `powerflow`, and `tape`
modules, which are in their own distributions (DESIGN.md 1.3); `--no-deps`
keeps the installed `arras`, and `arras-powerflow` is installed with its
dependencies (`numpy`, `scipy`, `arras-pypower`), which `arras` no longer
provides (arras-energy/arras#131). The tests use no network and no credentials
(the repository `conftest.py` turns `arras` module installs off), and
finish in about a minute, the validation included.

`conftest.py` runs each test in an empty temporary folder with empty
`arras.oclass.Class.registry` and `arras.module.Module.registry`, ignores
the `data` folder when collecting tests, and provides helpers (the
`helpers` fixture):

- `model()` and `run()`: GLM text after a UTC clock and the `powerflow`,
  `tape`, and `residential` modules (`implicit_enduses NONE` by default),
  optionally after `FEEDER`, a swing `triplex_node` feeding the triplex
  meter `meter` through a 0.1 ft lossless triplex line;
- `run_file()`: a GLM file of `data/`, with the Yakima TMY3 file and the
  players of `data/`;
- `errors()`, `warnings()`, `read_csv()`.

test_residential_module.py
--------------------------

The docstring examples and the README examples; registration (class order, parents, readiness
level, the enduse internal item added once) and globals; published
properties (enduse parts, `panel.` parts, units, keyword values and
defaults); globals set in the module block; implicit enduses refused; the
static weather and voltage warnings; enduse energy and heat gain
accumulation and the panel sum; handlers outside a run; property aliases.

test_residential_house.py
-------------------------

gridlabd's `test_HVAC_common_cool`, `test_HVAC_common_heat`,
`test_HVAC_peak_cool`, and `test_HVAC_peak_heat` (HVAC and meter energy
within gridlabd's tolerances, 0.5% of the reference ETP results) and
`test_HVAC_balance`; initialization defaults (geometry, R-values, window
SHGC and R-value, UA, sizing, system types), thermal integrity levels, the
legacy `system_type`; `e2solve()` against a brute-force check of the
first positive root; thermostat cycling within the deadband; panel loads
posted to and removed from the meter, and measured by it; a meter out of
service; breaker trips and reclosing; the ANSI voltage warning.

test_residential_zipload.py
---------------------------

gridlabd's `test_zipload_pow_en_hg`; the ZIP parts and power factors,
actual power, power factor sign, and heat gain; duty cycle; heat gain
only; no house parent; a parent that is not a house; demand response;
initialization errors.

test_residential_enduses.py
---------------------------

gridlabd's `test_evcharger_det_m1`, `test_evcharger_det_m1_default`, and
`test_evcharger_det_m1_minTS` (the state of charge asserted hourly
against gridlabd's players within 0.01%) and `test_rbsa` (the meter's
power on each phase each hour of the first week, against gridlabd's
output within 1e-5); and the behavior of each enduse class: the
appliance's states, lights (power factor, heat gain), plug loads,
occupant heat gain, a heating water heater, thermal storage, the
refrigerator's cycles, the freezer's "dt = 0" failure, the microwave's
cycle and checks, a clothes washer's phases and energy, the dishwasher
attached twice, the dryer's defaults, the range's oven and cooktop, the
EV charger's charging and demand profile (with gridlabd's block and day
type quirks), the default `evcharger_det` schedule, and `rbsa` errors.

test_validate_reference.py
--------------------------

The validation (`../_validate/validate_reference.py`, DESIGN.md 1.6): its
HVAC references and tolerances are those of `test_residential_house.py`,
its players and outputs are in `data/`, every case is within its
tolerance, and its table and metrics.

data/
-----

The ported gridlabd autotests, gridlabd's players and outputs, and the
weather and data files the tests read; provenance and the changes made for
`arras` are in `data/README.md`.
