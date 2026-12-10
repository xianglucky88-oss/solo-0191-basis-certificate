"""Identify an original row supporting a redundant canonical equation."""
from fractions import Fraction
from .eliminate import linear
from .transpose import transpose


def multiplier(basis, i):
    return linear(transpose(basis.matrix), tuple(Fraction(j == i) for j in range(len(basis.indices))))
