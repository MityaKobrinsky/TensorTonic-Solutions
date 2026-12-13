from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    u, c = np.unique(np.array(x), return_counts = True)
    return  {"mean": np.mean(x), "median": np.median(x), "mode": u[np.argmax(c)]}