import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    na = np.array(A)
    output = np.array([na[:, 0]])
    for i in range(1, na.shape[1]):
        output = np.vstack([output, na[:, i]])
    return output