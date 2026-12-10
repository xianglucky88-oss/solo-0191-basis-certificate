"""Runnable checks for the advanced algorithm workflows."""

from fractions import Fraction

from .basis_snapshot import snapshot
from .model import Model
from .parametric import perturbed, stability
from .reoptimize import reoptimize
from .verify import verify


def dual_pivot():
    model = Model(((1, -1),), (-2,), (1, -2))
    result = reoptimize(model, (0,))
    assert result.primal == (0, 2) and result.pivots == 1 and verify(model, result)


def warm_farkas():
    model = Model(((1, 2),), (-2,), (0, -1))
    result = reoptimize(model, (0,), 0)
    assert result.status == 'infeasible' and verify(model, result)
    assert reoptimize(Model(((1, -1),), (-2,), (1, -2)), (0,), 0).status == 'budget'


def warm_objective():
    model = Model(((1, 1),), (2,), (0, 3))
    result = reoptimize(model, (0,))
    assert result.primal == (0, 2) and result.pivots == 1 and verify(model, result)
    assert snapshot(model, result.basis).reduced == (-3, 0)


def rational_stability():
    model = Model(((1, 1),), (2,), (4, 1))
    window = stability(model, (0,), (1,), (-1, 1))
    assert (window.lower.value, window.upper.value) == (-2, Fraction(3, 2))
    target = perturbed(model, (1,), (-1, 1), Fraction(1, 2))
    result = reoptimize(target, (0,), 0)
    assert result.pivots == 0 and result.objective == window.value_at(Fraction(1, 2))
