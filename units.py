"""Unit conversion with dimension checking.

Every unit maps to a factor to SI and a dimension vector over (m, kg, s, K, A).
A conversion is allowed only when both sides have the same vector, so a wrong
unit fails loudly instead of giving a plausible wrong number. Factors: NIST SP 811.

  parse("N/mm^2")            -> (1e6, (-1, 1, -2, 0, 0))
  convert(1, "kip", "kN")    -> 4.448222
  convert(20, "degC", "K")   -> 293.15 (a lone temperature is absolute)
"""
import re

M, KG, S, K, A = ((1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (0, 0, 1, 0, 0), (0, 0, 0, 1, 0),
                  (0, 0, 0, 0, 1))


def _dims(*parts):
  """Sum of (base, exponent) pairs as a dimension vector."""
  return tuple(sum(b[i] * e for b, e in parts) for i in range(5))


LENGTH, MASS, TIME, TEMP = M, KG, S, K
FORCE = _dims((KG, 1), (M, 1), (S, -2))
PRESSURE = _dims((FORCE, 1), (M, -2))
ENERGY = _dims((FORCE, 1), (M, 1))
POWER = _dims((ENERGY, 1), (S, -1))
VOLUME = _dims((M, 3))

LBF = 4.4482216152605
PSI = LBF / 0.0254 ** 2

# name: (factor to SI, dimensions, takes SI prefixes)
UNITS = {
    "m": (1, LENGTH, True), "ft": (0.3048, LENGTH, False), "in": (0.0254, LENGTH, False),
    "yd": (0.9144, LENGTH, False), "mi": (1609.344, LENGTH, False),
    "g": (1e-3, MASS, True), "lbm": (0.45359237, MASS, False), "tonne": (1000, MASS, False),
    "short_ton": (907.18474, MASS, False),
    "s": (1, TIME, True), "min": (60, TIME, False), "h": (3600, TIME, False),
    "day": (86400, TIME, False), "yr": (31557600, TIME, False),
    "K": (1, TEMP, False), "degC": (1, TEMP, False), "degF": (5 / 9, TEMP, False),
    "degR": (5 / 9, TEMP, False),
    "A": (1, A, True), "V": (1, _dims((POWER, 1), (A, -1)), True), "Hz": (1, _dims((S, -1)), True),
    "N": (1, FORCE, True), "lbf": (LBF, FORCE, False), "kip": (1000 * LBF, FORCE, False),
    "Pa": (1, PRESSURE, True), "psi": (PSI, PRESSURE, False), "ksi": (1000 * PSI, PRESSURE, False),
    "psf": (LBF / 0.3048 ** 2, PRESSURE, False), "bar": (1e5, PRESSURE, False),
    "atm": (101325, PRESSURE, False),
    "J": (1, ENERGY, True), "Wh": (3600, ENERGY, True), "BTU": (1055.05585262, ENERGY, False),
    "W": (1, POWER, True), "hp": (745.69987158, POWER, False),
    "L": (1e-3, VOLUME, True), "gal": (3.785411784e-3, VOLUME, False),
}
PREFIXES = {"G": 1e9, "M": 1e6, "k": 1e3, "c": 1e-2, "m": 1e-3, "u": 1e-6, "µ": 1e-6, "n": 1e-9}
AMBIGUOUS = {"lb": ("lbm", "lbf"), "ton": ("tonne", "short_ton"), "tons": ("tonne", "short_ton")}
OFFSET_K = {"K": 0, "degC": 273.15, "degF": 459.67 * 5 / 9, "degR": 0}  # K = value*factor + offset
SUPERSCRIPT = {"²": "2", "³": "3"}
FACTOR = re.compile(r"^([A-Za-zµ_]+?)(?:\^(-?\d+)|(\d+))?$")


class UnitError(ValueError):
  pass


def _one(name):
  if name in AMBIGUOUS:
    raise UnitError(f"'{name}' is ambiguous: use {' or '.join(AMBIGUOUS[name])}")
  if name in UNITS:
    return UNITS[name][:2]
  if len(name) > 1 and name[0] in PREFIXES and name[1:] in UNITS and UNITS[name[1:]][2]:
    factor, dims, _ = UNITS[name[1:]]
    return PREFIXES[name[0]] * factor, dims
  raise UnitError(f"unknown unit '{name}'")


def parse(unit):
  """(factor to SI, dimension vector) for a unit string."""
  text = "".join(SUPERSCRIPT.get(c, c) for c in unit.replace(" ", ""))
  if not text:
    raise UnitError("empty unit")
  num, _, den = text.partition("/")
  factor, dims = 1.0, (0, 0, 0, 0, 0)
  for sign, part in ((1, num), (-1, den)):
    if not part:
      continue
    for piece in re.split(r"[*·]|(?<!\^)-", part):
      match = FACTOR.match(piece)
      if not match:
        raise UnitError(f"cannot read '{piece}' in '{unit}'")
      f, d = _one(match.group(1))
      power = sign * int(match.group(2) or match.group(3) or 1)
      factor *= f ** power
      dims = tuple(a + b * power for a, b in zip(dims, d))
  return factor, dims


def same_dimension(a, b):
  return parse(a)[1] == parse(b)[1]


def convert(value, src, dst):
  """`value` in `src` expressed in `dst`; refuses units of different dimensions."""
  (fs, ds), (fd, dd) = parse(src), parse(dst)
  if ds != dd:
    raise UnitError(f"dimensions differ: '{src}' is {ds}, '{dst}' is {dd} (m, kg, s, K, A)")
  s, d = src.strip(), dst.strip()
  if s in OFFSET_K and d in OFFSET_K:  # lone temperatures are absolute readings
    kelvin = value * fs + OFFSET_K[s]
    return (kelvin - OFFSET_K[d]) / fd
  return value * fs / fd
