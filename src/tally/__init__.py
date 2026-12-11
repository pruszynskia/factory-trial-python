"""Sum the numbers in a text file, one per line."""


def total(lines):
    return sum(float(x) for x in lines if x.strip())


def mean(lines):
    values = [float(x) for x in lines if x.strip()]
    return sum(values) / len(values) if values else 0.0
