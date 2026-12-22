import numpy as np

def fit_score(actual, predicted):
    actual = np.asarray(actual, dtype=float)
    predicted = np.asarray(predicted, dtype=float)

    model_misses = np.sum((actual - predicted) ** 2)
    lazy_misses = np.sum((actual - actual.mean()) ** 2)

    if lazy_misses == 0:  # every day sold the same
        return 1.0 if model_misses == 0 else 0.0
    return 1 - model_misses / lazy_misses