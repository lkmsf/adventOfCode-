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
    inp = inp.splitlines() 

edges = defaultdict(set) 
ids = set()
for row in inp: 
    a, bs = row.split('-')
    bs = bs.split(',') 

    ids |= set(bs + [a]) 
    
    for b in bs: 
        edges[a].add(b)
        edges[b].add(a)

# lets figure out what order to place pieces starting from our known values 
puzzle = {'1': (47, 30), '2': (29,59), '3': (56,35)}

order = [{'1'}]
seen = order[0].copy()
while len(seen) != len(ids): 
    inner = order[-1]
    neighbors =[y for x in inner for y in edges[x]]

    neighbors = set([y for x in inner for y in edges[x]]) - seen
    seen |= neighbors

    order.append(neighbors)

order = [y for group in order for y in group]

# now we go through that order and try to place pieces 
# so I know it's more efficient to logic this out but we could also just use recursion and avoid 
#   fiddly coordinates 
upper_x = 29 + math.sqrt(len(ids))
upper_y = 30 + math.sqrt(len(ids))
def get_neighbors(coor): 
    x,y = coor
    neighbors = [(x - 1, y), (x+1, y), (x, y-1), (x, y+1)]
    return {(x,y) for (x,y) in neighbors if x >= 0 and y >= 0 and x <= upper_x and y <= upper_y}

def solve():
    paths = deque([(puzzle, 1)])
    
    while True:
    
        curr_puzzle, i =  paths.popleft()
        piece_to_place = order[i]
    
        # get neighbors that we've already placed 
        placed_neighbors = [(x, curr_puzzle[x]) for x in edges[piece_to_place] if x in curr_puzzle]
        
        # this piece must be orthagonal to all neighbors, within bounds, and not on top a different piece
        possible_places = [get_neighbors(coor) for _, coor in placed_neighbors]
        if len(possible_places) > 1:
            possible_places =  set.intersection(*possible_places)
        else:
            possible_places = possible_places[0]
        
        # make sure it doesn't conflict with an already placed piece 
        if piece_to_place in curr_puzzle:
            if not curr_puzzle[piece_to_place] in possible_places:
                continue
            paths.append((curr_puzzle, i + 1))
            continue
    
        # we can't place a piece where one already is
        possible_places = possible_places - set(curr_puzzle.values()) 
        
        for place in possible_places:
            new_puzzle = curr_puzzle.copy()
            new_puzzle[piece_to_place] = place
    
            if len(new_puzzle) == len(ids):
                return new_puzzle
    
            paths.append((new_puzzle, i + 1)) 
    return None


#puzzle = {'1': (11,20), '2': (10, 22), '3': (12,20)}
puzzle = solve()
print(puzzle['2026']) 
