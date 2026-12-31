import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    
    mat = np.array(X, dtype=float)
    norm = np.sum(mat, axis = 0,keepdims=True) / mat.shape[0]
    devi = mat - norm
    cov = (devi.T @ devi) / (mat.shape[0] - 1)
    
    deno = np.sqrt(np.sum((devi ** 2), axis=0, keepdims=True) / (devi.shape[0] - 1))
    denominator = (deno.T @ deno)
    
    return cov / denominator 