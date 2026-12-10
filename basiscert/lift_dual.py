"""Restore normalized and removed constraint positions in a certificate."""
from fractions import Fraction


def lift(y, indices, signs):
    result = [Fraction(0)] * len(signs)
    for value, i in zip(y, indices, strict=True):
        result[i] = signs[i]*value
    return tuple(result)
