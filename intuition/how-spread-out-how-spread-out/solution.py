import math

def spread(values):
    centre = sum(values) / len(values)
    squared_gaps = [(v - centre) ** 2 for v in values]
    return math.sqrt(sum(squared_gaps) / len(values))