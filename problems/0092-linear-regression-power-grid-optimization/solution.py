import math
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
PI = 3.14159

def power_grid_forecast(consumption_data):
    # 1) Subtract the daily fluctuation (10 * sin(2π * i / 10)) from each data point.
    # 2) Perform linear regression on the detrended data.
    # 3) Predict day 15's base consumption.
    # 4) Add the day 15 fluctuation back.
    # 5) Round, then add a 5% safety margin (rounded up).
    # 6) Return the final integer.
    consumption_data = np.array(consumption_data)
    f = np.array([float(10*np.sin(2*np.pi*i/10)) for i in range(1,11)])
    dt = consumption_data - f
    day = np.array([i for i in range(1,11)])
    df = pd.DataFrame(dt)
    l = pd.DataFrame(day)
    model = LinearRegression()
    model.fit(l,df)
    x = pd.DataFrame([15])
    yp = model.predict(x)
    f15 = 10*np.sin(2*np.pi*15/10)
    prediction = yp[0,0] + f15
    p = prediction * 1.05
    return int(np.ceil(p))
