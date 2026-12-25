import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    x = np.array(matrix)
    if mode == "row":
        means = x.mean(axis=1)
    elif mode == "column":
        means = x.mean(axis=0)

    return means