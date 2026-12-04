from collections import Counter, defaultdict
from itertools import combinations, chain, accumulate
import re
import math
import sys
import numpy as np
sys.path.append(".."); import util

inputFile = "test.in" if len(sys.argv) > 1 else "data.in"

with open(inputFile) as f:
    inp = f.read().strip()
    inp = inp.splitlines() 

inp = [x.split(" -> ") for x in inp]

rocks = set()
for line in inp: 
    points = [x.split(",") for x in line]
    cx, cy = points[0]
    rocks.add((cx, cy))
    for x, y in points[1:]: 
        dx, dy = np.sign(x - cx), np.sign(y - cy)
        while True:
            

