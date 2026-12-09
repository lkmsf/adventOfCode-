from collections import Counter, defaultdict
from itertools import combinations, chain 
import re
import statistics
import math
import sys
sys.path.append("../")
from utils import clean_ranges

input_file = "data.in" if len(sys.argv) == 1 else "test.in" if len(sys.argv[1]) == 1 else sys.argv[1]

with open(input_file) as f:
    inp = f.read().strip()
    inp = inp.splitlines() 

inp = [x.split(' is ') for x in inp]

direct_ins = {}
offset_ins = {}
middle_ins = {}

for key, val in inp:
    if m := re.match(r"at (\d+),(\d+)", val):
        direct_ins[key] = (int(m.group(1)), int(m.group(2)))
    elif m := re.match(r"([-+]\d+),([-+]\d+) from (\w+)", val):
        offset_ins[key] = (int(m.group(1)), int(m.group(2)), m.group(3))
    elif m := re.match(r"between (\w+) and (\w+)", val):
        middle_ins[key] = (m.group(1), m.group(2))
    else:
        print(key, val)
        assert(False)

       

def get_loc(target):
    if target in direct_ins:
        return direct_ins[target]

    if target in offset_ins: 
        dx, dy, label = offset_ins[target] 
        label_loc = get_loc(label)
        x, y = label_loc[0] + int(dx), label_loc[1] + int(dy)
        direct_ins[target] = (x,y) 
        return (x,y) 
    
    if target in middle_ins:
        l0, l1 = middle_ins[target]

        l0 = get_loc(l0)
        l1 = get_loc(l1)

        x, y = ((l0[0] + l1[0])/2, (l0[1] + l1[1])/2)

        direct_ins[target] = (x,y)

        return (x,y) 

    assert(False) 



print(get_loc('SHOVEL'))




