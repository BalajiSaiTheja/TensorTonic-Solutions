from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    arr = np.array(x)
    mean = np.mean(arr)
    vals, inv = np.unique(arr , return_inverse=True)
    mode = vals[np.bincount(inv).argmax()]
    meadian = np.median(x)
    
    return {
         "mean": mean, "median": meadian, "mode": mode 
    }