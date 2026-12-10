"""A tagged solver result with the certificate appropriate to its status."""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Result:
    status: str
    pivots: int
    primal: tuple = ()
    dual: tuple = ()
    ray: tuple = ()
    basis: tuple = ()
    objective: Fraction | None = None
