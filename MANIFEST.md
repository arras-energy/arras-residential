# MANIFEST

Map of the `arras-energy/arras-residential` repository. Every tracked file
is covered by one row or glob below; check with
`python3 .github/check_manifest.py`. Update this file in the same PR that
adds, moves, or deletes a file.

## Start here

1. `CLAUDE.md` — conventions and working rules
2. `DESIGN.md` — decisions (group 15 keeps its `arras` numbers)
3. `src/residential/__init__.py` — package docs, `load()`, the event handlers, the enduse internal item
4. `src/residential/house.py` — the house: ETP model, HVAC, thermostat, panel
5. `src/residential/_common.py` — shared helpers (the value helpers come from `arras._values`)

## Task index

- Change a class's properties or behavior: the class module (`src/residential/<class>.py`), its docstring; tests in `src/residential/_test/test_residential_enduses.py` (enduses, `rbsa`), `test_residential_house.py`, or `test_residential_zipload.py`; registration and published properties in `test_residential_module.py`
- Change the enduse properties or the enduse internal item: `src/residential/_base.py` (`enduse_properties()`), `src/residential/residential_enduse.py`, `src/residential/__init__.py` (`enduse_syncall()`); decision 15.2
- Change the coupling with `powerflow` (house loads on the triplex meter): `src/residential/house.py` and, in `arras-energy/arras`, `src/powerflow/_module.py` and `triplex_node.py` (decision 15.5)
- Change the value helpers (`get_double()`, `set_complex()`, ...) or `gl_debug()`: in `arras-energy/arras` (`src/arras/_values.py`, `src/arras/_core.py`; decision 1.1)
- Port or change an autotest: `src/residential/_test/data/` and its `README.md`; the test that runs it
- Re-run the validation: `src/residential/_validate/validate_reference.py`; results in `src/residential/_validate/README.md`
- Update docs: the docstrings (pdoc), `README.md` (its examples are doctests)
- Update the data dictionary after a class, property, or global changes: `python3 .github/datamodel.py` (writes `DATAMODEL.json` and `DATAMODEL.md`; `REFERENCES` in it names the classes each `object` property refers to, `GROUPS` splits the class diagram)
- Release: `pyproject.toml` version; see the eudoxys-package checklist

## Package

| Path | Purpose | Notes |
|---|---|---|
| `src/residential/__init__.py` | package docs, `load()`, `classes()`, `enduse_syncall()`, the event handlers, the globals | pdoc landing page; entry point `residential:load`; tested by `_test/test_residential_module.py` |
| `src/residential/residential_enduse.py` | `ResidentialEnduse`: class `residential_enduse` | base of the enduses; tested by every test |
| `src/residential/house.py` | `House`: class `house` (gridlabd `house_e`); `e2solve()` | 1700 lines; tested by `_test/test_residential_house.py` |
| `src/residential/zipload.py` | `ZIPload`: class `ZIPload` | tested by `_test/test_residential_zipload.py` |
| `src/residential/appliance.py`, `src/residential/waterheater.py`, `src/residential/lights.py`, `src/residential/refrigerator.py`, `src/residential/clotheswasher.py`, `src/residential/dishwasher.py`, `src/residential/occupantload.py`, `src/residential/plugload.py`, `src/residential/microwave.py`, `src/residential/range.py`, `src/residential/freezer.py`, `src/residential/dryer.py`, `src/residential/evcharger.py`, `src/residential/thermal_storage.py`, `src/residential/evcharger_det.py` | the other enduse classes, one per module | tested by `_test/test_residential_enduses.py` |
| `src/residential/rbsa.py` | `Rbsa`: class `rbsa` | tested by `_test/test_residential_enduses.py` |
| `src/residential/_common.py` | messages, state (`Members`, module and object state), flags, enduse helpers; value helpers from `arras._values` | private |
| `src/residential/_base.py` | `ResidentialClass`: registration; `prop()`, `keywords()`, `enduse_properties()` | private |

## Tests and validation

| Path | Purpose | Notes |
|---|---|---|
| `src/residential/_test/README.md` | how to run the tests, what each checks | |
| `src/residential/_test/conftest.py` | registry reset, `helpers` fixture (`model()`, `run()`, `run_file()`, `FEEDER`) | |
| `src/residential/_test/test_*.py` | tests | fast, no network; `test_validate_reference.py` runs the validation |
| `src/residential/_test/data/README.md` | provenance of the autotests, players, outputs, and weather; changes made for `arras` | |
| `src/residential/_test/data/test_*.glm` | gridlabd autotests ported to `arras` | curated |
| `src/residential/_test/data/test_HVAC_*_zippwr.csv` | ZIP schedules of the cooling autotests, as players | curated |
| `src/residential/_test/data/*.player` | gridlabd's `evcharger_det` state of charge | gridlabd-written; asserted by the autotests, compared by the validation |
| `src/residential/_test/data/data_sample_NHTS.csv` | NHTS vehicle data of the `evcharger_det` autotests | curated |
| `src/residential/_test/data/test_rbsa.csv` | RBSA data file | curated; 280 kB; don't read, use `head` |
| `src/residential/_test/data/test_rbsa_meter.csv` | gridlabd's `test_rbsa` meter output, first week | gridlabd-written |
| `src/residential/_test/data/WA-Yakima_Air_Terminal.tmy3` | Yakima TMY3 weather | copy of the `arras-climate`, `arras-commercial`, and `arras-generators` file; 1.7 MB; don't read, use `head` |
| `src/residential/_validate/README.md` | validation: inputs, procedure, results | |
| `src/residential/_validate/validate_reference.py` | error metrics against gridlabd's HVAC, EV charger, and RBSA references | run by hand and by `_test/test_validate_reference.py` |

## Repository

| Path | Purpose | Notes |
|---|---|---|
| `README.md` | user overview, installation, examples | examples are doctests |
| `CLAUDE.md` | assistant guidance | |
| `DESIGN.md` | package design and decisions | |
| `MANIFEST.md` | this file | |
| `DATAMODEL.json` | data dictionary: globals, classes, published properties, `object` references | generated by `.github/datamodel.py`; 189 kB, don't read, use `jq` |
| `DATAMODEL.md` | Mermaid class diagrams of the data dictionary | generated by `.github/datamodel.py` |
| `CONTRIBUTING.md` | contributor guide | approved-issue rule |
| `TODO.md` | roadmap | |
| `pyproject.toml` | packaging, entry point, pytest and coverage settings | version here |
| `requirements.txt` | dependencies (`arras` and `arras-climate` from GitHub) | |
| `Makefile` | `make docs`, `make test`, `make manifest`, `make datamodel` | |
| `conftest.py` | turns `arras` module installs off in tests | |
| `LICENSE` | MIT | |
| `.gitignore` | | |
| `.gitattributes` | line endings; weather files kept byte for byte | |
| `.github/workflows/validate.yaml` | CI: manifest, data model, pylint, tests, coverage | also weekly; installs `arras-assert`, `arras-climate`, `arras-powerflow`, and `arras-tape` for the autotests |
| `.github/workflows/deploy-pages.yml` | docs and coverage report to GitHub Pages | after Validation on `main` |
| `.github/workflows/approved-issue.yaml` | closes new contributors' PRs without an approved issue | `workflow_run` after the trigger below; runs from `main` |
| `.github/workflows/approved-issue-trigger.yaml` | starts the approved-issue check for each opened, reopened, or edited PR | `pull_request`, read-only, runs no PR code |
| `.github/workflows/assign-issues.yaml` | assigns unassigned issues | |
| `.github/check_manifest.py` | checks this file | |
| `.github/datamodel.py` | writes `DATAMODEL.json` and `DATAMODEL.md` from the registered classes; `--check` reports them out of date | run by hand and by CI (`--check`); only `REFERENCES` and `GROUPS` are module-specific |

## Don't read

`docs/` (generated), `htmlcov/`, `.venv/`, `*.egg-info/`, `DATAMODEL.json`, `src/residential/_test/data/WA-Yakima_Air_Terminal.tmy3` and `test_rbsa.csv` in full, `src/residential/house.py` in full unless the task is in it.
