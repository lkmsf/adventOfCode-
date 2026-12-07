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

inp = [x.strip('[]') for x in inp.split(' ')]

def do_op(op, num):
    if op == 'bksp':
        return num // 10
    elif op == 'oct':
        return int(str(oct(num))[2:])
    elif len(op) == 1:
        return (num * 10) + int(op[-1])
    elif len(op) == 4:
        return int(str(num).replace(op[0], op[-1]))
    elif op[0] == '*':
        return num * int(op[1])
    elif op[0] == '/':
        return int(num / int(op[1]))
    else:
        assert(False) 

def do_ops(ops, num):
    for op in ops: 
        print(f"Doing op {op} on num: ", end="") 
        num = do_op(op, num)
        print(f"{num}")
    return num

def possible_numbers(num, num_ops, used_ops): 
    if num_ops < 0:
        return {}

    possible_nums = {num: used_ops}
    for op in inp: 
        result = do_op(op, num)
        possible_nums |= possible_numbers(result, num_ops - 1, used_ops + [op])
    
    return possible_nums

nums = possible_numbers(0, 3, [])
for x in sorted(list(nums.items())): print(x)

print(sum(nums))
#
#print(nums)
#
#print(sum({int(x) for x in nums}))






