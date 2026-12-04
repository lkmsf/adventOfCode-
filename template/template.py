from collections import Counter, defaultdict
from itertools import combinations, chain, accumulate
import re
import math
import sys
sys.path.append(".."); import util

inputFile = "test.in" if len(sys.argv) > 1 else "data.in"

with open(inputFile) as f:
    inp = f.read().strip()
    inp = inp.splitlines() 
    inp = inp.split("\n\n")

inp = [int(x) for x in inp]
inp = [x.split() for x in inp]


