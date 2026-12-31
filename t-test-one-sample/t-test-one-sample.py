import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    mat = np.array(x,dtype=float)
    x_ = sum(x) / len(x)
    s = np.sqrt(np.sum((mat - x_)**2) / (mat.size - 1))

    numer = x_ - mu0
    denom = s / (mat.size ** 0.5)

    return numer / denom