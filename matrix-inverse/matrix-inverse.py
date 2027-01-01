import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code here
    mat = np.array(A,dtype=float)
    rows , cols = mat.shape
    I = np.eye(rows,dtype=float)
    arg_mat = np.hstack((mat,I))

    for i in range(rows):
        if abs(arg_mat[i,i]) < 1e-12:
            return None
        arg_mat[i] = arg_mat[i] / arg_mat[i,i]
        for j in range(rows):
            if j != i:
                arg_mat[j] = arg_mat[j] - arg_mat[j,i] * arg_mat[i]

    return arg_mat[:,cols:]