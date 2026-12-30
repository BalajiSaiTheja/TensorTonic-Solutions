import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    mat = np.array(X,dtype=float)
    mean = mat.mean(axis=0)
    Xc = X - mean

    
    return (Xc.T @ X) / (mat.shape[0] - 1)