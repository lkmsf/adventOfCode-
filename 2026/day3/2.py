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

num_rows = len(inp)
num_cols = len(inp[0])

for ri, row in enumerate(inp):
	for ci, col in enumerate(row): 
		if col == '#':
			trees.add((ri, ci))

num_sqs = 0

for (r1, c1) in trees: 

	# this is "horizontal" line 
	for (r2, c2) in trees: 
		if r2 < r1 or c2 <= c1:
			continue

		row_offset = r2 - r1
		col_offset = c2 - c1
		
		other_corners = [
			(r2 + col_offset, c2 - row_offset), 
			(r1 + col_offset, c1 - row_offset)
		]


		if all([x in trees for x in other_corners]):
			num_sqs += 1


print(num_sqs)
