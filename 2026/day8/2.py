from collections import Counter, defaultdict
from itertools import combinations, chain 
import re
import statistics
import math
import sys
sys.path.append("../")
from bisect import bisect


input_file = "data.in" if len(sys.argv) == 1 else "test.in" if len(sys.argv[1]) == 1 else sys.argv[1]

with open(input_file) as f:
    inp = f.read().strip()
    inp = inp.splitlines() 

seed, start, length = [x.split(':')[1].strip() for x in inp]
start = int(start) - 1 + 100000000000000
length = int(length)

# how many steps would we need to take?  and where are those cuts? 
length_cuts = [0, len(seed)] 
i = 1
while length_cuts[-1] < start + length: 
    length_cuts.append(length_cuts[-1] + i) 
    i += 1

mem = {}
def get_password(i, j): 
    if (i,j) in mem: 
        return mem[(i,j)]

    i_section = bisect(length_cuts, i) - 1
    j_section = bisect(length_cuts, j) - 1
    
    # abcde a cb edc caed ebcae
    #    5  6  7  8  11  15
    #          i     j
    #          2     4

    password = ""
    if i_section == 0: 
        password += seed[i:j] 
        i_section += 1

    for section in range(i_section, j_section + 1): 
        section_start = length_cuts[section]
        section_end = length_cuts[section + 1]
        
        substr_start = max(section_start, i) 
        substr_end = min(section_end, j) 
    
        # now we need to figure out what section this substr came from 
        # [0, 5, 6, 8, 11, 15, 20, 26, 33, 41, 50, 60, 71]
        # 0     1 2  3   4     5
        # abcde a cb edc caed ebcae
         #   aed  
    
        # 0     1   2   3    4     5
        # abc|de a| cb edc c|aed| ebcae

        # d  -> offset of 3   len(4) - 3 - 1 is offset from index 4
        # get the reverse index = len(string) - i - 1 
        source_str_start = section + (section - (substr_end - section_start) - 1) 
        #  4 + (4 - (15 - 11 )-1) = 4 + 4 - 4 - 1 = 3  yay! 
        source_str_end = section + (section - (substr_start - section_start) - 1) 
        source_str = get_password(source_str_start, source_str_end)

        # then we just reverse it
        password += source_str[::-1]
    
    mem[(i,j)] = password
    return password


print(get_password(start, start + length)) 

