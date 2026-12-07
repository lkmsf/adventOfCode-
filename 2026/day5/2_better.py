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

inp = [x.strip('[]') for x in inp.split(' ')]

def do_op(op, num):
    if op == 'bksp':
        return num // 10
    elif op == 'oct':
        return int(str(oct(num))[2:])
    elif len(op) == 1: #[n]
        return (num * 10) + int(op[-1])
    elif len(op) == 4: #[a->b]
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

def possible_numbers(num):
    seen = {num}
    queue = deque([num]) 
   
    while queue: 
        curr_state = queue.popleft() 

        for op in inp: 
            result = do_op(op, curr_state)

            if result >= 10000:
                continue
            if result in seen: 
                continue

            seen.add(result) 
            queue.append(result) 

    return seen

    
nums = possible_numbers(0)

print(sum(nums))





