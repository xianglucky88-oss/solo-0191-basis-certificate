"""Convert supported input scalars to exact rationals."""
from fractions import Fraction


def rational(value):
    if isinstance(value, bool) or not isinstance(value, (int, str, Fraction)):
        raise ValueError('use integers, rational strings or Fraction objects')
    return Fraction(value)
