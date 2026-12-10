from dataclasses import dataclass
from fractions import Fraction

from .basis_snapshot import snapshot
from .columns import column
from .model import Model
from .rational import rational
from .vector import dot, matvec


@dataclass(frozen=True)
class Boundary:
    value: Fraction
    active: tuple


@dataclass(frozen=True)
class Stability:
    """Exact closed parameter interval throughout which the selected basis is optimal."""

    lower: Boundary | None
    upper: Boundary | None
    objective: tuple

    def contains(self, value):
        value = rational(value)
        return (self.lower is None or value >= self.lower.value) and (self.upper is None or value <= self.upper.value)

    def value_at(self, value):
        value = rational(value)
        if not self.contains(value):
            raise ValueError('parameter is outside the certified interval')
        constant, linear, quadratic = self.objective
        return constant + value * (linear + value * quadratic)


def _slopes(model, db, dc):
    db, dc = tuple(map(rational, db)), tuple(map(rational, dc))
    if len(db) != len(model.b) or len(dc) != len(model.c):
        raise ValueError('parameter directions must match model dimensions')
    return db, dc


def perturbed(model, rhs_direction, cost_direction, value):
    db, dc = _slopes(model, rhs_direction, cost_direction)
    value = rational(value)
    return Model(model.a, tuple(b + value * d for b, d in zip(model.b, db)),
                 tuple(c + value * d for c, d in zip(model.c, dc)))


def _ends(inequalities):
    lows, highs = {}, {}
    for name, value, slope in inequalities:
        if slope:
            active = lows if slope > 0 else highs
            active.setdefault(-value / slope, []).append(name)
    lo, hi = max(lows, default=None), min(highs, default=None)
    return (Boundary(lo, tuple(lows[lo])) if lo is not None else None,
            Boundary(hi, tuple(highs[hi])) if hi is not None else None)


def stability(model, indices, rhs_direction, cost_direction):
    basis = snapshot(model, indices)
    if not (basis.primal_feasible and basis.dual_feasible):
        raise ValueError('reference basis must be optimal')
    db, dc = _slopes(model, rhs_direction, cost_direction)
    x_slope = matvec(basis.inverse, db)
    basis_cost = tuple(model.c[j] for j in basis.indices)
    cost_slope = tuple(dc[j] for j in basis.indices)
    inequalities = [(('primal', j), x, dx) for j, x, dx in zip(basis.indices, basis.primal, x_slope)]
    basic = set(basis.indices)
    for j in range(len(model.c)):
        if j not in basic:
            dual_slope = dot(cost_slope, column(basis.canonical, j))
            inequalities.append((('reduced', j), -basis.reduced[j], dual_slope - dc[j]))
    lower, upper = _ends(inequalities)
    return Stability(lower, upper, (dot(basis_cost, basis.primal),
                                   dot(basis_cost, x_slope) + dot(cost_slope, basis.primal),
                                   dot(cost_slope, x_slope)))
