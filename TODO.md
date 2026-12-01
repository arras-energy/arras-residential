# Package

- [x] Move the `residential` package from `arras` to its own distribution (see `DESIGN.md` group 1, arras-energy/arras#97)
- [x] Validation against gridlabd's HVAC, EV charger, and RBSA references (see `src/residential/_validate/`)
- [x] Create the `approved` and `priority: *` labels
- [x] Move the open `arras` issues specific to the package (arras-energy/arras#85 to #88, now #1 to #4)
- [x] GitHub Pages deploys from the Documentation workflow (https://arras-energy.github.io/arras-residential)
- [x] Re-run Validation after arras-energy/arras#97 is merged (arras-energy/arras#98, merged 2026-11-28; Validation passes on `main` since 2026-11-30, with `arras-powerflow` installed, #5)
- [x] Data dictionary `DATAMODEL.json` and its Mermaid diagrams `DATAMODEL.md`, maintained by `.github/datamodel.py` (decision 1.8, #7)
- [ ] First release (`YEAR.MONTH.0`), after arras-energy/arras#97 is on `arras` `main`

# Module

- [x] All 19 classes of gridlabd's `module/residential`, the enduse internal item, and the `residential::` globals (decisions 15.1, 15.10, 15.13)
- [x] gridlabd's `test_zipload_pow_en_hg`, `test_HVAC_*`, `test_evcharger_det_*`, and `test_rbsa` autotests ported (decisions 15.9, 15.14)
- [ ] Loadshapes, schedules, and the shaped modes of the enduse classes (#2)
- [ ] Implicit enduses (#1, after #2)
- [ ] Panel dump (#3)
- [ ] Smart breaker method `circuit` (#4)
- [ ] Port the residential autotests that need loadshapes or schedules (after #2)
- [ ] Raise test coverage of the experimental classes (`dishwasher`, `dryer`, `waterheater` are under 50%)
