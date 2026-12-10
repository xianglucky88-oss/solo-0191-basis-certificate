"""Extract basis and entering columns without transposing the input."""
def column(a, j):
    return tuple(row[j] for row in a)


def select(a, indices):
    return tuple(tuple(row[j] for j in indices) for row in a)
