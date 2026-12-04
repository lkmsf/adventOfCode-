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

def all_equal(l): 
    print("   ", l)

    # for each index in the string 
    for i, _ in enumerate(l[0]):
        # using substr notation to ignore chars past string length 
        letter_group = [x for val in l if ((x := val[i: i+1]) != '?' and x)]

        if not all(letter_group[0] == item for item in letter_group[1:]):
            return False
        
    return True

def get_min_instructions(curr):
    print(curr) 
    # only get factors that divide the string easily 
    for s_len in range(1, len(curr) + 1):
        substrs = [curr[i:i+s_len] for i in range(0, len(curr), s_len)]

        if all_equal(substrs):
            return len(substrs[0])

    assert(False) 

num_instructions = [get_min_instructions(barcode) for barcode in inp]
print(num_instructions)
print(sum(num_instructions))
