import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    mat = np.array(X,dtype=float)
    rows, cols = mat.shape

    mat_c = mat - mat.mean(axis=0)
    C = (mat_c.T @ mat_c) / (rows - 1)
    eigen_vals , eigen_vec = np.linalg.eigh(C)

    idx = np.argsort(eigen_vals)[::-1]
    eigen_vec = eigen_vec[:, idx[:k]]
    return mat_c @ eigen_vec