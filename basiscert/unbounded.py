"""Verify a feasible start and a ray with strictly improving objective."""
from .feasible import feasible
from .vector import dot, matvec


def unbounded(model, x, ray):
    return (feasible(model, x) and len(ray) == len(model.c) and all(value >= 0 for value in ray)
            and not any(matvec(model.a,ray)) and dot(model.c,ray) > 0)
