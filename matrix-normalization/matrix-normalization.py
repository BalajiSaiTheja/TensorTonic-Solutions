import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    type = {"l1" : 1 , "l2" : 2 , "max" : np.inf}
    mat = np.asarray(matrix,dtype=float)
    
    if mat.size == 0:
        return mat.copy()
        
    n = np.linalg.norm(mat.ravel() if axis is None else mat ,ord=type[norm_type],axis = axis, keepdims=True)
    
    np.divide(mat, n, out=mat, where=(n != 0))
    return mat