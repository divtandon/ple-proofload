"""Tests for units.py: unit conversion with dimension checking.

units.py (repo root) must provide:
  UnitError(ValueError)
  parse(unit) -> (factor_to_SI, (m, kg, s, K, A) exponents)
  convert(value, src, dst) -> float
  same_dimension(a, b) -> bool

Grammar: factors joined by '*', '·' or '-'; one '/' (everything after it is divided);
exponents as '^n', a trailing digit ('m3'), or '²'/'³'; surrounding spaces ignored.
Reference values: NIST SP 811.
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
units = pytest.importorskip("units", reason="units.py not written yet")

approx = lambda x: pytest.approx(x, rel=1e-6)  # noqa: E731


# --- parse: factor to SI and dimension vector (m, kg, s, K, A) ---

def test_parse_base_and_derived():
    assert units.parse("m") == (approx(1), (1, 0, 0, 0, 0))
    factor, dims = units.parse("kN")
    assert factor == approx(1000) and dims == (1, 1, -2, 0, 0)


def test_parse_division_and_exponent():
    factor, dims = units.parse("N/mm^2")
    assert factor == approx(1e6) and dims == (-1, 1, -2, 0, 0)  # a pressure


# --- convert: plain factors ---

@pytest.mark.parametrize("value, src, dst, want", [
    (1, "ft", "m", 0.3048),
    (1, "kip", "kN", 4.4482216),
    (1, "psi", "kPa", 6.8947573),
    (1, "kN·m", "lbf*ft", 737.56215),
    (1, "m²", "ft^2", 10.763910),
    (1, "m3", "L", 1000),
    (1, "N/mm^2", "MPa", 1),
    (1, "kWh", "kJ", 3600),
    (2, "h", "s", 7200),
])
def test_convert(value, src, dst, want):
    assert units.convert(value, src, dst) == approx(want)


def test_convert_ignores_spaces_and_accepts_dash():
    assert units.convert(1, "  kN · m ", "kN*m") == approx(1)
    assert units.convert(1, "ft-lbf", "lbf*ft") == approx(1)


# --- temperatures: absolute values use offsets, compounds use sizes ---

def test_absolute_temperatures():
    assert units.convert(20, "degC", "K") == approx(293.15)
    assert units.convert(212, "degF", "degC") == approx(100)
    assert units.convert(0, "degF", "degR") == approx(459.67)


def test_degree_inside_compound_is_a_size():
    # W/m*degC means W/(m·degC); a 1-degree step in C equals 1 K
    assert units.convert(1, "W/m*degC", "W/m*K") == approx(1)


# --- dimension checks (the dimensional-analysis idea: both sides must have the same vector) ---

def test_same_dimension():
    assert units.same_dimension("kN*m", "J")
    assert not units.same_dimension("kN", "kg")


def test_mismatched_dimensions_refused():
    with pytest.raises(units.UnitError, match="dimensions"):
        units.convert(1, "kN", "m")


# --- errors: clear, never a silent wrong answer ---

def test_unit_error_is_a_value_error():
    assert issubclass(units.UnitError, ValueError)


def test_unknown_unit_named():
    with pytest.raises(units.UnitError, match="furlong"):
        units.convert(1, "furlong", "m")


@pytest.mark.parametrize("ambiguous, choices", [("lb", ("lbm", "lbf")), ("ton", ("tonne", "short_ton"))])
def test_ambiguous_units_refused_with_choices(ambiguous, choices):
    with pytest.raises(units.UnitError) as err:
        units.convert(1, ambiguous, "kg")
    assert all(c in str(err.value) for c in choices)
