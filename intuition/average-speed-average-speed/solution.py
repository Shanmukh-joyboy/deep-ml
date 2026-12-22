import numpy as np
def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    speeds = np.array(speeds)
    s = 60/speeds
    p = np.sum(s)
    return len(speeds)*60/(p)  
