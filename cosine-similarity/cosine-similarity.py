import numpy as np

def vector_prod(a: list, b: list) -> float:
    return np.sum(np.array(a) * np.array(b))

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    x = math.sqrt(vector_prod(a, a)) * math.sqrt(vector_prod(b, b))
    return vector_prod(a, b) / x if x != 0 else 0