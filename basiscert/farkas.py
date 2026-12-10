"""Verify a strict separating hyperplane for an inconsistent system."""
from .price import prices
from .vector import dot


def farkas(model, y):
    return prices(model, y, (0,)*len(model.c)) and dot(model.b,y) < 0
