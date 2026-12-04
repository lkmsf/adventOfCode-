from collections import Counter, defaultdict
from itertools import combinations, chain, accumulate
import numpy as np
import re
import statistics
import math
import sys
from functools import cmp_to_key

inputFile = "test.in" if len(sys.argv) > 1 else "data.in"

with open(inputFile) as f:
    inp = f.read().strip()
    inp = inp.split("\n\n")

addBrackets = lambda x: x if type(x) is list else [x]

inp.append("[[2]] \n [[6]]")
inp = [list(map(eval, x.split("\n"))) for x in inp]
inp = [a for x in inp for a in x]

def compare(l1, l2, i): 
    if l1 == l2: return 0
    if type(l1) is int and type(l2) is int:
        return l1 - l2
    l1 = addBrackets(l1)
    l2 = addBrackets(l2)
    if i >= len(l1) or i >= len(l2):
        return len(l1) - len(l2)
    result = compare(l1[i], l2[i], 0) 
    if result is 0: 
        result = compare(l1, l2, i + 1)
    return result

    
sortedList = sorted(inp, key = cmp_to_key(lambda a, b: compare(a, b, 0)))
print(sortedList)
 
two = sortedList.index([[2]]) + 1
six = sortedList.index([[6]]) + 1
print(two, six)
print(two * six)