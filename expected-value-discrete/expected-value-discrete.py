import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    xarr = np.array(x)
    parr = np.array(p)
    
    return np.sum((xarr*parr))