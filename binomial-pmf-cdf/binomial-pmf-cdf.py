import math

def get_pmf(n,k,p):
    comb = math.comb(n,k)
    return comb * (p**k) * ((1-p) ** (n-k))
    
def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    i = range(k+1)
    pmf = list(map(lambda i : math.comb(n,i) * (p**i) * ((1-p) ** (n-i)),i))
    cmf = sum(pmf)
    return {"pmf": pmf[-1], "cdf": cmf}