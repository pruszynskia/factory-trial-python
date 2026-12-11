"""Sum the numbers in a text file, one per line."""


def total(lines):
    return sum(float(x) for x in lines if x.strip())
