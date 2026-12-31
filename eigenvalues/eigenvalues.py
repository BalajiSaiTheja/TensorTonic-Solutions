import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here
    mat = np.array(matrix)
    eigen = np.linalg.eigvals(mat).real

    return np.sort(eigen)