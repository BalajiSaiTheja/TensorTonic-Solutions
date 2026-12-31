import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    lada_pow = lam ** k
    denominator = math.exp(lam) * math.factorial(k)
    pmf = float(lada_pow / denominator)
    cmf = sum([(lam ** i) / float(math.exp(lam) * math.factorial(i)) for i in range(k+1)])
    return  {"pmf": pmf, "cdf": cmf}