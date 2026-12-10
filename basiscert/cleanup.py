"""Pivot out zero artificial variables or drop redundant constraints."""
from .basis import inspect
from .delete_row import delete, remove
from .direction import direction
from .dual_row import multiplier
from .nonbasic import nonbasic
from .replace import replace


def cleanup(model, indices, width, allowance):
    rows = tuple(range(len(model.b)))
    while any(j >= width for j in indices):
        basis = inspect(model, indices)
        i = next(i for i, j in enumerate(indices) if j >= width)
        j = next((j for j in nonbasic(width, indices) if direction(model, basis, j)[i]), None)
        if j is not None:
            allowance.pivot()
            indices = replace(indices, i, j)
        else:
            k = next(k for k, value in enumerate(multiplier(basis, i)) if value)
            model, rows, indices = delete(model, k), remove(rows, k), remove(indices, i)
    return model, indices, rows
