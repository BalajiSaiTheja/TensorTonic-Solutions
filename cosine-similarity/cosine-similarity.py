import math
import numpy as np
def magnitude(x:list):
    squuares = sum([n**2 for n in x])
    return math.sqrt(squuares)
def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    m_a = magnitude(a)
    m_b = magnitude(b)
    if(m_a == 0.0 or m_b == 0.0):
        return 0.0
    
    numerator = np.dot(a,b)
    return numerator / (m_a * m_b)