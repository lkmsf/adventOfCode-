inp = "".join(open("data.in").read().splitlines())

def get_min_instructions(curr):
    # greedy problem: take the smallest susbtr length that would work (most repetitions) 
    #   we're trying if substrings of length substr_len would work
    for substr_len in range(1, len(curr) + 1):
        
        # grab a "column" of letters per substrings of this length 
        # so length of 2 and 'o??v???y' (substrs are o?_?v_??_?y)
        #   gives us [{o, ?, ?, ?}, {?, v, ?, y}] = [{o, ?}, { v, ?, y} ]
        letter_groups = [
                set(curr[i_within_substr::substr_len])
                    for i_within_substr in range(substr_len)]

        # now make sure each letter "column" is the same or ? or past substr len
        if all( len(letter_group - {'?', ' '}) <= 1 
                for letter_group in letter_groups):
            return substr_len

    
    assert(False) 

print(get_min_instructions(inp))
