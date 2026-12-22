import numpy as np
def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    scores = np.array(scores)
    weights = np.array(weights)
    w = np.dot(scores, weights)
    we = np.sum(weights)
    return w/we

