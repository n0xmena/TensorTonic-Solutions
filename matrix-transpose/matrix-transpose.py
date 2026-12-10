import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.asarray(A)
    x, y = A.shape
    a = np.zeros((y, x))
    for i in range(x):
        for j in range(y):
            a[j][i] = A[i][j]

    return a