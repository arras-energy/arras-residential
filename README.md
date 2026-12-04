[![Validation](https://github.com/arras-energy/arras-residential/actions/workflows/validate.yaml/badge.svg)](https://github.com/arras-energy/arras-residential/actions/workflows/validate.yaml)
[![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Farras-energy.github.io%2Farras-residential%2Fcoverage%2Fbadge.json)](https://arras-energy.github.io/arras-residential/coverage/)
[![Documentation](https://github.com/arras-energy/arras-residential/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/arras-energy/arras-residential/actions/workflows/deploy-pages.yml)

# arras-residential

The gridlabd `residential` module for [Arras Energy](https://www.arras.energy/), implemented in Python for the [`arras`](https://github.com/arras-energy/arras) engine. Its objects model homes and the loads in them during an `arras` simulation: a `house` (gridlabd's `house_e`) computes the indoor air and mass temperatures with the equivalent thermal parameter (ETP) model, runs its heating, cooling, and fan system from a thermostat, and supplies the HVAC system and the enduse loads attached to it from a panel of circuits with breakers. The house takes its weather from a `climate` object and its circuit voltages from its parent `triplex_meter`, to which it posts its panel's load for the `powerflow` solution. The package provides every class of gridlabd's `module/residential`: `house`, the enduse loads (`ZIPload`, `appliance`, `waterheater`, `lights`, `plugload`, `occupantload`, `refrigerator`, `freezer`, `microwave`, `range`, `clotheswasher`, `dishwasher`, `dryer`, `evcharger`, `evcharger_det`, `thermal_storage`, all deriving from `residential_enduse`), `rbsa` (a building load on a meter from RBSA load shapes), and the `residential::` globals. The classes gridlabd marks experimental keep its defects, which each class's documentation lists. Loadshapes, and so implicit enduses, are not modeled: models set `residential::implicit_enduses` to `NONE`. The package reproduces gridlabd's HVAC, EV charger, and RBSA autotest results within their tolerances (see `src/residential/_validate/README.md`).

## Documentation

See https://arras-energy.github.io/arras-residential for the classes, their properties and behavior, and the differences from gridlabd.

See https://arras-energy.github.io/arras for the `arras` engine, and https://docs.gridlabd.us/ for HiPAS GridLAB-D.

## Installation

`arras` installs this package itself the first time a model loads the module (`module residential;`) and no installed package provides it: it finds this repository, `arras-energy/arras-residential`, and installs it with `pip` into the running Python (see `arras.model.install_module()`). To install it ahead of time, for example on a computer without network access at run time:

```bash
pip install "arras-residential @ git+https://github.com/arras-energy/arras-residential"
```

The package needs Python 3.12 and `arras`, which `pip` installs from `arras-energy/arras` when it is not installed already; an installed `arras` is kept. Houses get their weather from the `climate` module (distribution `arras-climate`), which `arras` installs in the same way when a model loads it; without a `climate` object a house uses `residential::default_outdoor_temperature`.

## Example

A model loads the module as gridlabd does, with `module residential;`. A house with a ZIP load on a triplex meter, fed by a swing node through a short lossless triplex line so that the meter measures the house's load:

```python
>>> from arras import Model, Runner
>>> import residential
>>> m = Model()
>>> m.read_glm("""
... clock { timezone "UTC"; starttime "2020-01-01 00:00:00"; stoptime "2020-01-01 06:00:00"; }
... module powerflow;
... module residential { implicit_enduses NONE; }
... object triplex_node { name source; phases AS; nominal_voltage 120; bustype SWING; }
... object triplex_line_conductor { name tlc; resistance 1e-9; geometric_mean_radius 0.0111; }
... object triplex_line_configuration { name tlcfg; conductor_1 tlc; conductor_2 tlc; conductor_N tlc; insulation_thickness 0.08; diameter 0.368; }
... object triplex_line { phases AS; from source; to meter; length 0.1; configuration tlcfg; }
... object triplex_meter { name meter; phases AS; nominal_voltage 120;
...     object house { name home; heating_setpoint 68; cooling_setpoint 75; air_temperature 70; mass_temperature 70;
...         object ZIPload { name tv; base_power 1.2; power_fraction 0.6; current_fraction 0.2; impedance_fraction 0.2;
...             power_pf 1; current_pf 1; impedance_pf 1; };
...     };
... }
... """)
>>> Runner(model=m).returncode
0
>>> m.get_property("home", "system_mode")    # 70 degF is inside the setpoints
'OFF'
>>> residential.get_complex(m, "home", "panel.power")    # kW
(1.2+0j)
>>> round(residential.get_complex(m, "meter", "measured_power").real)    # W
1200
```

The classes are registered in gridlabd's order:

```python
>>> [oclass.name for oclass in residential.classes()]
['residential_enduse', 'appliance', 'house', 'waterheater', 'lights', 'refrigerator', 'clotheswasher', 'dishwasher', 'occupantload', 'plugload', 'microwave', 'range', 'freezer', 'dryer', 'evcharger', 'ZIPload', 'thermal_storage', 'evcharger_det', 'rbsa']
```

## Maintenance

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install -e . pytest pytest-cov
pip install --no-deps "arras-assert @ git+https://github.com/arras-energy/arras-assert" \
    "arras-climate @ git+https://github.com/arras-energy/arras-climate" \
    "arras-tape @ git+https://github.com/arras-energy/arras-tape"
pip install "arras-powerflow @ git+https://github.com/arras-energy/arras-powerflow"
pytest --cov                                                # tests, with coverage
python3 src/residential/_validate/validate_reference.py    # values against gridlabd's references
python3 .github/check_manifest.py                           # MANIFEST.md covers every file
python3 .github/datamodel.py                                # DATAMODEL.json and DATAMODEL.md from the classes
make docs                                                   # documentation in docs/
```

The ported gridlabd autotests load the `assert`, `climate`, `powerflow`, and `tape` modules, so the tests need `arras-assert`, `arras-climate`, `arras-powerflow`, and `arras-tape`; `--no-deps` keeps the installed `arras`, and `arras-powerflow` is installed with its dependencies (`numpy`, `scipy`, `arras-pypower`), which `arras` no longer provides (arras-energy/arras#131). To test with an `arras` working copy rather than its `main`, install it first (`pip install -e ../arras`); `pip` keeps it. See `src/residential/_test/README.md` for what the tests check and `src/residential/_validate/README.md` for the validation. The coverage report for `main` is published at https://arras-energy.github.io/arras-residential/coverage/.

Contributors: see [CONTRIBUTING.md](CONTRIBUTING.md). The design and its decisions are in [DESIGN.md](DESIGN.md), a map of the files in [MANIFEST.md](MANIFEST.md), and the data dictionary of the classes in [DATAMODEL.json](DATAMODEL.json), with its Mermaid diagrams in [DATAMODEL.md](DATAMODEL.md).

## Source Code Repositories

See https://github.com/arras-energy for the project's repositories.
