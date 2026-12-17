import numpy as np


def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    a = np.array(list).reshape(3, 3)

    def stats(func):
        return [func(a, axis=0).tolist(), func(a, axis=1).tolist(), func(a).tolist()]

    calculations = {
        'mean': stats(np.mean),
        'variance': stats(np.var),
        'standard deviation': stats(np.std),
        'max': stats(np.max),
        'min': stats(np.min),
        'sum': stats(np.sum),
    }

    return calculations
