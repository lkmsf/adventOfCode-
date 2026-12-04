from collections import Counter, defaultdict
from itertools import combinations, chain, accumulate
import re
import math
import sys
sys.path.append(".."); import util

inputFile = "test.in" if len(sys.argv) > 1 else "data.in"

with open(inputFile) as f:
    inp = f.read().strip()
    inp = inp.splitlines() 

inp = [list(x) for x in inp]

elves = set()
for r, row in enumerate(inp):
    for c, val in enumerate(row): 
        if val == "#":
            elves.add((r, c))

def printPretty(elves): 
    util.printFromPoints(elves, rowRange=(0, 12), colRange=(0, 14))

# north, south, west, east
D = util.DIR
orderCheck = [[D.top, (D.topLeft, D.top, D.topRight)], 
              [D.bot, (D.botLeft, D.bot, D.botRight)],
              [D.left, (D.topLeft, D.left, D.botLeft)],
              [D.right, (D.topRight, D.right, D.botRight)]]

def findNewLoc(curr, elves): 
    for i in range(4): 
        dr, dc = orderCheck[i]
        checkLocs = util.getNeighbors(curr, dirs = dc)
        if not any(x in elves for x in checkLocs): 
            return util.sumByElem(curr, dr)
    return curr

def doRound(elves):
    nextMapping = {}
    for r, c in elves: 
        if not any(x in elves for x in util.getNeighbors((r, c), dirs = 8)):
            val = (r, c)
        else: 
            val = findNewLoc((r, c), elves)
        nextMapping[(r, c)] = val

    freq = Counter(nextMapping.values())
    newElves = set()
    for oldLoc, newLoc in nextMapping.items(): 
        if freq[newLoc] == 1: 
            newElves.add(newLoc)
        elif freq[newLoc] >= 2:
            newElves.add(oldLoc) 
        else:
            assert(False)

    return newElves

dir = 0
for i in range(10):
    newElves = doRound(elves)
    orderCheck = orderCheck[1:] + [orderCheck[0]]
    elves = newElves

rs = [x[0] for x in elves]
cs = [x[1] for x in elves]
total = (max(rs) - min(rs) + 1) * (max(cs) - min(cs) + 1)
print(total - len(elves))

