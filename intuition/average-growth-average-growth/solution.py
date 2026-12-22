import numpy as np
def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    factors = np.array(factors)
    n = 1
    for i in factors:
        n = n*i
    m = len(factors)    
    return n**(1/m) 
