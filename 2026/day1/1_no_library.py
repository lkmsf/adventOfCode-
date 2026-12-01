input_file = "test.in"
input_file = "data.in"

with open(input_file) as f:
    inp = f.read().strip()
    inp = inp.splitlines() 

inp = [int(x) for x in inp]

counts = {}
for x in inp:
	if x not in counts:
		counts[x] = 0
	counts[x] += 1

vals = [k for k, v in counts.items()]

sorted_vals = sorted(vals, key = counts.get) 

a, b, c = sorted_vals[-3:]

print(a*b*c)
