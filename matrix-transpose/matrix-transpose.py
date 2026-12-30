import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    arr = np.array(A)
    rows,cols = arr.shape
    trans = np.empty((cols,rows) , dtype=np.ndarray)

    for r in range(rows):
        for c in range(cols):
            trans[c,r] = arr[r,c]

    return trans
