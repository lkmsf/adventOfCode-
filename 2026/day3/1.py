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

trees = set()
row_trees = defaultdict(set)

for ri, row in enumerate(inp):
	for ci, col in enumerate(row): 
		if col == '#':
			trees.add((ri, ci))
			row_trees[ri].add(ci)

print(trees) 
print(row_trees)

num_sqs = 0

for (r1, c1) in trees: 
	possible_c2s = [x for x in row_trees[r1] if x > c1]
	print((r1, c1), "possible ", possible_c2s)

	# now we can try each c2
	for c2 in possible_c2s: 
		print("trying ", c2)
		dist = c2 - c1
		r2 = r1 + dist
		
		if ((r2, c1) in trees) and ((r2, c2) in trees): 
			square = ((r1, c1), (r2, c1), (r1, c2), (r2, c2))
			print(f"we found a sq in {square}")

			num_sqs += 1


print(num_sqs)

	 			

