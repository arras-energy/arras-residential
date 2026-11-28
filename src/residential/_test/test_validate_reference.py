"""The validation (`../_validate/validate_reference.py`, decision 1.6):
every case is within its tolerance, and the validation uses the same
references and tolerances as the autotest tests"""
# pylint: disable=missing-function-docstring

import importlib.util
import os

import pytest

import test_residential_house

PATH = os.path.join(os.path.dirname(__file__), "..", "_validate", "validate_reference.py")

def _validation():
    spec = importlib.util.spec_from_file_location("validate_reference", PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

validation = _validation()

def test_references():
    """The HVAC references and tolerances are those of the HVAC autotest
    tests, and every player and output the validation reads is in the test
    data folder"""
    assert {name: values[1:] for name, values in validation.HVAC.items()} == test_residential_house.HVAC
    for name in list(validation.EVCHARGER.values()) + list(validation.RBSA.values()):
        assert os.path.isfile(os.path.join(validation.DATA, name)), name
    for name in list(validation.HVAC) + list(validation.EVCHARGER):
        assert os.path.isfile(os.path.join(validation.DATA, f"{name}.glm")), name

@pytest.mark.parametrize("case", validation.cases())
def test_validate(case):
    """Every value of the case is within its tolerance"""
    rows = validation.validate([case])
    assert rows and all(row["values"] > 0 for row in rows)
    assert [row for row in rows if row["outside"]] == []

def test_table():
    """The table has a row per case, and an unknown case is refused"""
    rows = [{"case": "x", "values": 1, "max_abs": 0.5, "at_abs": "row 2 a", "max_rel": 0.0,
        "at_rel": "", "rms_rel": 0.0, "outside": 1}]
    assert validation.table(rows).splitlines()[2] == "| x | 1 | 0.5 | row 2 a | 0 | - | 0 | 1 |"
    with pytest.raises(ValueError, match="unknown case"):
        validation.validate(["nonesuch"])

def test_metrics():
    """Errors, relative errors (not for a zero reference), and the count
    outside the tolerance"""
    row = validation.metrics("m", [("a", 1.1, 1.0), ("b", 0.0, 0.0), ("c", 0.5, 0.0)], lambda ref: 0.2)
    assert row["values"] == 3 and row["outside"] == 1
    assert row["max_abs"] == 0.5 and row["at_abs"] == "c"
    assert row["max_rel"] == pytest.approx(0.1) and row["at_rel"] == "a"
    inf, nan = float("inf"), float("nan")
    assert validation.metrics("m", [("a", inf, inf), ("b", nan, nan)], lambda ref: 0)["outside"] == 0
    assert validation.metrics("m", [("a", inf, 1.0), ("b", nan, 1.0)], lambda ref: 0)["outside"] == 2
    assert validation._polar("+2+90d") == pytest.approx(2j) # pylint: disable=protected-access
    assert validation._polar("+1.5+2j") == complex(1.5, 2) # pylint: disable=protected-access

def test_failed_run():
    """A run that fails is an error, not a row of metrics"""
    class Failed: # pylint: disable=too-few-public-methods
        returncode, stderr = 5, ["ERROR: x"]
    with pytest.raises(RuntimeError, match="exit code 5"):
        validation._failed("x", Failed()) # pylint: disable=protected-access
