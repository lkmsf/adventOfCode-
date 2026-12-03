trees = { (r, c) for r, row in enumerate(open('data.in'))
		for c, val in enumerate(row)
		if val == '#' }


squares = [
	# get top left & top right corner	
	#	cols >= so we don't grab top right & botton right

	((dr := r2 - r1) > 0)  and    
	((dc := c2 - c1) >= 0)  and 


	# now do bottom left, botton right exist? 
	{(r1 + dc, c1 - dr), (r2 + dc, c2 - dr)} < trees
		
	for (r1, c1) in trees 
	for (r2, c2) in trees	
]

print( sum(squares)) 
