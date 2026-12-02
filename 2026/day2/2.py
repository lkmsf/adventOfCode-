import sys
sys.path.append("../")

input_file = "data.in" 

with open(input_file) as f:
    inp = f.read().strip()

if len(sys.argv) > 1: 
	inp = sys.argv[1]
	print(f"using test input: {inp}")


# roads are roygbv repeating 
# 	fancy idea to add r to the end to make r fancy sort  sort actually work
offsets = {c:i for i,c in enumerate('roygbvr')}


# first we need to fancy sort the program
inp = sorted(inp, key = offsets.get, reverse = True) 

print(f"new path is {inp}")

distance = 0
curr_offset = 0

for step in inp: 
	step_offset = offsets[step]
	
	step_diff = (step_offset - curr_offset) % 6

	if step_diff == 0: 
		step_diff = 6

	print(f"starting at {curr_offset}, going to {step_offset}, our distance is {step_diff}")
	distance += step_diff

	curr_offset = step_offset 

print(distance)
