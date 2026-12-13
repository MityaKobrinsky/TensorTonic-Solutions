import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    an = np.array(a)
    bn = np.array(b)
    x = math.sqrt(sum(an * an) * sum(bn * bn))
    return sum(an * bn) / x if x != 0 else 0