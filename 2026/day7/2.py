from collections import Counter, defaultdict, namedtuple
from itertools import combinations, chain 
import re
import statistics
import math
import sys
from typing import NamedTuple
sys.path.append("../")
import sympy as sp 

input_file = "data.in" if len(sys.argv) == 1 else "test.in" if len(sys.argv[1]) == 1 else sys.argv[1]

with open(input_file) as f:
    inp = f.read().strip()
    inp = inp.splitlines() 

inp = [x.split(' is ') for x in inp]

eqs = []

def sym_point(name):
    return sp.Point(sp.Symbol(f"{name}_x"), sp.Symbol(f"{name}_y"))

symbol_points = set()

# first lets just parse 
for key, val in inp:
    if m := re.match(r"at (\d+),(\d+)", val):
        x, y  = int(m.group(1)), int(m.group(2))
        
        s1 = sym_point(key) 
        eqs.append(sp.Eq(x, s1.x))
        eqs.append(sp.Eq(y, s1.y))

        symbol_points.add(s1) 

    elif m := re.match(r"([-+]\d+),([-+]\d+) from (\w+)", val):
        dx, dy = int(m.group(1)), int(m.group(2))
        offset_from = m.group(3)

        key_s = sym_point(key) 
        offset_from_s = sym_point(offset_from) 
        
        eqs.append(sp.Eq(offset_from_s.x + dx, key_s.x))
        eqs.append(sp.Eq(offset_from_s.y + dy, key_s.y))

        symbol_points.add(key_s) 
        symbol_points.add(offset_from_s) 

    elif m := re.match(r"between (\w+) and (\w+)", val):
        left, right = m.group(1), m.group(2)
       
        left_s = sym_point(left)
        right_s = sym_point(right)
        key_s = sym_point(key)

        mid_s = left_s.midpoint(right_s) 
        
        eqs.append(sp.Eq(mid_s.x, key_s.x))
        eqs.append(sp.Eq(mid_s.y, key_s.y))

        symbol_points.add(left_s) 
        symbol_points.add(right_s) 
        symbol_points.add(key_s) 
    
    else:
        assert(False)


symbol_points = [a for point in symbol_points for a in [point.x, point.y]]

solution = sp.linsolve(eqs, symbol_points)

sol = {a: b for a,b in zip(symbol_points, list(solution)[0])}

goal = sym_point('X')

print(sol[goal.x], sol[goal.y])
