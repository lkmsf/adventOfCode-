import sys
sys.path.append("../")

input_file = "data.in" 

with open(input_file) as f:
    inp = f.read().strip()

if len(sys.argv) > 1: 
	inp = sys.argv[1]
	print(f"using test input: {inp}")


# roads are roygbv repeating 
offsets = {c:i for i,c in enumerate('roygbv')}

distance = 0
curr_offset = 0

for step in inp: 
	step_offset = offsets[step]
	
	# at 0, going to an offset of 3, our distance is 3 and it's simply step_offset - curr_offset
	# at 3, going to an offset of 4, our distance is 1 and it's simply step_offset - curr_offset
	# at 4, going to an offset of 1, we need to wrap around to get distance of 2 ((5 - 4) + 1) -> (5 - curr_offset) + step_offset
	#  so 4 -> 1 - 4 = -3  - this feels like what a negative mod would do - and I think it does 

	step_diff = (step_offset - curr_offset) % 6

	# I believe we have a edge case where we're moving to r and already at r - yeah we'd get zero	
	if step_diff == 0: 
		step_diff = 6
	
	print(f"starting at {curr_offset}, going to {step_offset}, our distance is {step_diff}")
	distance += step_diff

	curr_offset = step_offset 

print(distance)
