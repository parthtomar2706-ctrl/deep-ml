import math
def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    # Your code here
    mi = min(x)
    ma = max(x)

    ans = []

    for i in range(len(x)):
        if ma == mi:
            ans.append(0)
        else:
            ans.append((x[i] - mi) / (ma - mi))

    return ans
    pass