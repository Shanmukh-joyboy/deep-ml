import numpy as np

def online_simple_regression(xs, ys):
    N = len(xs)
    result = np.zeros((N, 2))

    x_mean = y_mean = Cxx = Cxy = 0.0

    for n, (x, y) in enumerate(zip(xs, ys), start=1):
        x, y = float(x), float(y)

        dx = x - x_mean              # uses the old mean
        x_mean += dx / n
        y_mean += (y - y_mean) / n

        Cxx += (dx * (x - x_mean) - Cxx) / n   # uses the new means
        Cxy += (dx * (y - y_mean) - Cxy) / n

        w1 = Cxy / Cxx if Cxx > 0 else 0.0
        w0 = y_mean - w1 * x_mean

        result[n - 1] = w0, w1

    return result