from collections import Counter, defaultdict
from itertools import combinations, chain, accumulate
import numpy as np
import re
import statistics
import math
import sys

inputFile = "test.in" if len(sys.argv) > 1 else "data.in"

with open(inputFile) as f:
    inp = f.read().strip()
    inp = inp.split("\n\n")

addBrackets = lambda x: x if type(x) is list else [x]

inp = [list(map(eval, x.split("\n"))) for x in inp]

def compare(l1, l2, i): 
    print(l1, l2, i)
    if l1 == l2: return None
    if type(l1) is int and type(l2) is int:
        return l1 < l2
    l1 = addBrackets(l1)
    l2 = addBrackets(l2)
    if i >= len(l1) or i >= len(l2):
        return i >= len(l1)
    result = compare(l1[i], l2[i], 0) 
    if result is None: 
        result = compare(l1, l2, i + 1)
    return result

vals = []
for i, (a, b) in enumerate(inp):
    print(a) 
    print(b)
    if compare(a, b, 0): 
        print("True")
        vals.append(i + 1)
    print()

print(vals)
print(sum(vals))
    
