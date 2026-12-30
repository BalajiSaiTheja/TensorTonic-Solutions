import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    arr = np.array(x)
    mean = np.mean(arr)
    variance = np.sum((arr - mean)**2) / (arr.size - 1)

    return { "variance": variance, "standard_deviation": np.sqrt(variance) }
    