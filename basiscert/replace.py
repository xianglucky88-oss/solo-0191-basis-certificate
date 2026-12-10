"""Exchange one position of a basis."""
def replace(indices, i, j):
    return indices[:i] + (j,) + indices[i+1:]
