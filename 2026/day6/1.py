from collections import Counter, defaultdict, deque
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

edges = defaultdict(set) 
ids = set()
for row in inp: 
    a, bs = row.split('-')
    bs = bs.split(',') 

    ids |= set(bs + [a]) 
    
    for b in bs: 
        edges[a].add(b)
        edges[b].add(a)

# strategy - I originally tried bfs but I think we can also just progressively trim off 
#   the outer edge of nodes

while len(edges) > 1: 
    print(edges) 
    leafs = {a:b for a,b in edges.items() if len(b) != 4} 
    keys_to_remove = set(leafs.keys())

    print("we are removing", keys_to_remove) 
    
    edges = {key: value - keys_to_remove for key,value in edges.items() if key not in keys_to_remove}

print(edges.keys()) 
