"""Iterate allowed columns in Bland order."""
def nonbasic(width, basis):
    members = set(basis)
    return (j for j in range(width) if j not in members)
