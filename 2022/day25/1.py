from collections import Counter, defaultdict
from itertools import combinations, chain, accumulate
import re
import math
import sys

inputFile = "test.in" if len(sys.argv) > 1 else "data.in"

with open(inputFile) as f:
    inp = f.read().strip()
    inp = inp.splitlines()

vals = ["=", "-", '0', '1', '2']
def findNum(x): 
    if not x: return 0
    return (5 * findNum(x[:-1])) + (vals.index(x[-1]) - 2)

def findSnafu(x):
    if not x: return ""
    fac, mod = divmod(x + 2, 5)
    return findSnafu(fac) + vals[mod]

nums = [findNum(x) for x in inp]
total = sum(nums)
print(total)
result = findSnafu(total)
print(result, findNum(result))
print(result)
        
#  4890  -> 4892 = (5 * 978) + 2
#       978 -> 980 = (5 * 196)
#           196 -> 198 = (5 * 39) + 3
#               39 -> 41 = (5 * 8) + 1
#                  8 -> 10 = (5 * 2) 
#                     2 -> 4 = (5 * 0) + 4