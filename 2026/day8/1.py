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

seed, start, length = [x.split(':')[1].strip() for x in inp]
start = int(start) 
length = int(length)

password = seed

i = 0
while len(password) < start + length: 
    substr = password[i: i + 1 +i] 
    password = password + substr[::-1]
    i += 1


print(password[start - 1: start - 1+ length])
