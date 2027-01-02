import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    mat = np.array(X , dtype=float)
    std = np.sqrt(mat.var(axis = axis,keepdims=True))
    mean = mat.mean(axis=axis,keepdims=True)

    safe_std = np.where(std < eps, 1.0 , std)
    return np.where(std < eps, 0.0, (mat - mean) / safe_std)