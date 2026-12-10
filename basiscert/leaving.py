"""Use the exact ratio test, breaking ties by basic column index."""
def leaving(basis, direction):
    ratios = ((x/d, j, i) for i, (x, j, d) in enumerate(zip(basis.primal, basis.indices, direction)) if d > 0)
    winner = min(ratios, default=None)
    return None if winner is None else winner[2]
