"""Pick the smallest index with strictly improving reduced cost."""
from .nonbasic import nonbasic
from .reduced import reduced


def entering(model, basis):
    return next((j for j in nonbasic(len(model.c), basis.indices) if reduced(model, basis.dual, j) > 0), None)
