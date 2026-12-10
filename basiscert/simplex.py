"""Optimize from a feasible basis using Bland's pivot rule."""
from .basis import inspect
from .direction import direction
from .entering import entering
from .leaving import leaving
from .ray import ray
from .replace import replace


def optimize(model, indices, allowance):
    while True:
        basis = inspect(model, indices)
        j = entering(model, basis)
        if j is None:
            return basis, None
        step = direction(model, basis, j)
        i = leaving(basis, step)
        if i is None:
            return basis, ray(len(model.c), indices, j, step)
        allowance.pivot()
        indices = replace(indices, i, j)
