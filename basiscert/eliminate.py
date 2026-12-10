"""Solve a nonsingular square system by exact Gauss-Jordan elimination."""
def linear(a, rhs):
    work = [list(row) + [value] for row, value in zip(a, rhs, strict=True)]
    for j in range(len(work)):
        index = next((i for i in range(j, len(work)) if work[i][j]), None)
        if index is None:
            raise ArithmeticError('singular basis')
        work[j], work[index] = work[index], work[j]
        pivot = work[j][j]
        work[j] = [value/pivot for value in work[j]]
        for i, row in enumerate(work):
            if i != j and row[j]:
                factor = row[j]
                work[i] = [value-factor*base for value, base in zip(row, work[j])]
    return tuple(row[-1] for row in work)
