Validation
----------

## Values against gridlabd's references

Does the package give the values that gridlabd gives for the same models?
The tests check that the ported gridlabd autotests pass their assertions
(decisions 15.9, 15.14); this measures how close the values are and
records the figures (decision 1.6). The class definitions are checked
against gridlabd's published properties by
`../_test/test_residential_module.py`.

Run it from the repository root, with the package, `arras-assert`,
`arras-climate`, `arras-powerflow`, and `arras-tape` installed:

	python3 src/residential/_validate/validate_reference.py [CASE ...]

`CASE` is the name of an autotest (`test_HVAC_common_cool`,
`test_evcharger_det_m1`, `test_rbsa`, ...). It prints a markdown table of
the metrics of each case and exits with the number of cases that have
values outside the tolerance. `../_test/test_validate_reference.py` runs
every case and checks that none has, so a change that moves a value
outside its tolerance shows up as a test failure. The whole validation
takes about 15 seconds.

### Inputs

| Input | File | Basis |
| ----- | ---- | ----- |
| HVAC reference energies and tolerances | `HVAC` in `validate_reference.py`, the same values as `../_test/test_residential_house.py` | the values and tolerances that gridlabd's `test_HVAC_common_cool`, `_common_heat`, `_peak_cool`, and `_peak_heat` autotests assert: the reference ETP results, with tolerances of 0.5% |
| EV state of charge | `../_test/data/data_EV_det_output_m1.player`, `data_EV_det_output_m1_default.player`, `data_min_new_EV_det_output_m1.player` | written by gridlabd (master 076e78a) for its `test_evcharger_det_*` autotests, which assert `battery_SOC` against them `within 0.01` |
| RBSA meter power | `../_test/data/test_rbsa_meter.csv` | gridlabd's meter output of `test_rbsa` for its first week, hourly (169 rows) |
| models | `../_test/data/test_HVAC_*.glm`, `test_evcharger_det_*.glm`, and the `test_rbsa` model of `../_test/test_residential_enduses.py` | the ported gridlabd autotests (changes in `../_test/data/README.md`) |
| weather | `../_test/data/WA-Yakima_Air_Terminal.tmy3` | the TMY3 file the HVAC autotests read |

### Procedure

1. For each case, copy the test data to a new temporary folder and run the
   autotest there with `arras.runner.Runner`, with module installs turned
   off (`run()`).
2. HVAC (`hvac()`): read the house's HVAC energy (`energy` for cooling,
   `panel.energy` for heating, kWh) and the meter's `measured_real_energy`
   (Wh) at the stop time, and compare them with gridlabd's values; a value
   is outside the tolerance when its error is larger than the autotest's
   tolerance.
3. EV state of charge (`evcharger()`): add a recorder of the
   `evcharger_det` object's `battery_SOC` that records on change (a
   recorder with an interval would add events, which move the autotest's
   own asserts), take the last value recorded at or before each time of
   gridlabd's player, and compare it with the player's value; a value is
   outside the tolerance when its error is larger than 0.01 (%), and a
   player time before the first record counts as outside.
4. RBSA (`rbsa()`): build `test_rbsa` as the test does, run it through
   2020-01-08 00:00 (one hour past the test, to cover every row of
   gridlabd's output), and compare the power of each phase each hour with
   gridlabd's (polar values); a value is outside the tolerance when its
   error is larger than `1e-9 + 1e-5*|reference|` (the 6 significant
   digits of gridlabd's recorders). Missing or extra rows count as outside.
5. Metrics (`metrics()`): the number of values, the largest absolute and
   relative errors and where they occur, the root mean square relative
   error (over the nonzero references), and the number of values outside
   the tolerance.

### Results

2026-11-28, `arras-residential` 0.0.0 (the code moved from `arras`
916a114), `arras` with arras-energy/arras#97, Python 3.12.3:

| Case | Values | Max abs error | at | Max rel error | at | RMS rel error | Outside tolerance |
| ---- | -----: | ------------: | -- | ------------: | -- | ------------: | ----------------: |
| test_HVAC_common_cool energy (kWh) | 1 | 0.0155 | house:6 | 0.00147 | house:6 | 0.00147 | 0 |
| test_HVAC_common_cool meter energy (Wh) | 1 | 11.6 | meter | 0.000422 | meter | 0.000422 | 0 |
| test_HVAC_common_heat panel.energy (kWh) | 1 | 0.118 | house:6 | 0.00325 | house:6 | 0.00325 | 0 |
| test_HVAC_common_heat meter energy (Wh) | 1 | 118 | meter | 0.00325 | meter | 0.00325 | 0 |
| test_HVAC_peak_cool energy (kWh) | 1 | 0.0106 | house:6 | 0.000494 | house:6 | 0.000494 | 0 |
| test_HVAC_peak_cool meter energy (Wh) | 1 | 8.03 | meter | 0.000209 | meter | 0.000209 | 0 |
| test_HVAC_peak_heat panel.energy (kWh) | 1 | 0.0749 | house:6 | 0.00121 | house:6 | 0.00121 | 0 |
| test_HVAC_peak_heat meter energy (Wh) | 1 | 74.8 | meter | 0.00121 | meter | 0.00121 | 0 |
| test_evcharger_det_m1 battery_SOC (%) | 45 | 0.006 | 2009-06-04 18:00:00 PDT | 8.81e-05 | 2009-06-04 18:00:00 PDT | 3.81e-05 | 0 |
| test_evcharger_det_m1_default battery_SOC (%) | 24 | 0.0001 | 2009-06-01 02:00:00 PDT | 1.27e-06 | 2009-06-01 02:00:00 PDT | 2.59e-07 | 0 |
| test_evcharger_det_m1_minTS battery_SOC (%) | 45 | 0 | - | 0 | - | 0 | 0 |
| test_rbsa meter power (W) | 507 | 0.0933 | row 6 measured_power_A | 5.95e-06 | row 100 measured_power_A | 2.71e-06 | 0 |

Every value is within its tolerance. The HVAC energies are within 0.33% of
gridlabd's reference ETP results (tolerance 0.5%); the EV states of charge
within 0.006 (tolerance 0.01); the RBSA meter powers within 6e-6 relative
(tolerance 1e-5).

### Known gaps

- The HVAC references are four energies per autotest, read at the stop
  time rather than at the asserts' in-service times (19 to 47 s later in
  gridlabd), at which `arras` has no event (`../_test/data/README.md`).
- `test_HVAC_common_heat` is closest to its tolerance (0.33% of the 0.5%);
  random initial values differ from gridlabd's (decision 15.6), which may
  account for part of it. The cause is not identified.
- Only the classes with gridlabd outputs that `arras` can reproduce are
  validated: `house`, `ZIPload` (in the HVAC autotests), `evcharger_det`,
  and `rbsa`. The other enduse classes are checked by behavior tests only;
  gridlabd's autotests of them use loadshapes or schedules (#2).
- No threshold beyond the autotests' tolerances is set (eudoxys-package
  guidelines: no thresholds before results are reviewed).

### Comparison with published methods

The ETP house model and its HVAC reference results are those of gridlabd's
`house_e` (Taylor et al., *GridLAB-D Technical Support Document:
Residential End-Use Module Version 1.0*, PNNL-17694, 2008); this
validation compares against gridlabd's implementation, not against
measured homes.
