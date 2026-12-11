import numpy as np
def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    # Your code here
    matrix = np.array(matrix)
    if matrix.shape[0] == matrix.shape[1] and np.linalg.matrix_rank(matrix)==matrix.shape[0] and np.linalg.det(matrix)!=0:
        a = np.linalg.inv(matrix)
        return a
    return None