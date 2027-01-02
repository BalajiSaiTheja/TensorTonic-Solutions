import numpy as np
def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    cate = np.array(categories)
    tar = np.array(targets,dtype=float)

    unique_val,idx = np.unique(cate,return_inverse=True)
    sums = np.bincount(idx,weights=tar)
    counts = np.bincount(idx)

    mean = sums / counts
    encoded = mean[idx]

    return encoded
    