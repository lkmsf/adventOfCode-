from collections import Counter, defaultdict, deque
from itertools import combinations, chain, accumulate
import re
import math
import sys

inputFile = "test.in" if len(sys.argv) > 1 else "data.in"

with open(inputFile) as f:
    inp = f.read().strip()
    inp = inp.splitlines() 

inp = [list(x) for x in inp]
minR, maxR, minC, maxC = 1, len(inp) - 2, 1, len(inp[0]) - 2
print(minR, maxR, minC, maxC)
print(minR, maxR, minC, maxC)
start = (0, [i for i, v in enumerate(inp[0]) if v == "."][0])
end = (len(inp) - 1, [i for i, v in enumerate(inp[-1]) if v == "."][0])

symToDir = {"<":(0, -1), ">":(0, 1), "^":(-1, 0), "v": (1, 0)}
dirToSym = {val:key for key, val in symToDir.items()}

valid = set()
bliz = defaultdict(list)
for r, row in enumerate(inp):
    for c, val in enumerate(row): 
        if val != "#": 
            valid.add((r, c))
        if val not in ["#", "."]: 
            bliz[(r, c)].append(symToDir[val])

def printPretty(blizs, locs): 
    val = 5
    val2 = 8
    for r in range(val + 1): 
        for c in range(val2 + 1): 
            char = "."
            if (r, c) in blizs:
                curr = blizs[(r, c)]
                char = len(curr) if len(curr) > 1 else dirToSym[curr[0]]
            if (r, c) in locs: 
                char = "E"
            print(char, end = "")
        print()
    print()

sumByElem = lambda l1, l2: tuple(a + b for a, b in zip(l1, l2))

def getNeighbors(curr, bliz):
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0), (0, 0)]
    possibles = [sumByElem(curr, x) for x in dirs]
    possibles = [x for x in possibles if x in valid]
    clear = [x for x in possibles if x not in bliz]
    return clear

def moveBliz(blizs):
    def nextPosBliz(curr, d): 
        nextR = curr[0] + d[0]
        if nextR > maxR: nextR = minR
        if nextR < minR: nextR = maxR
        nextC = curr[1] + d[1]
        if nextC > maxC: nextC = minC
        if nextC < minC: nextC = maxC
        return (nextR, nextC)
    
    newBlizs = defaultdict(list)
    for key, vals in blizs.items(): 
        for dir in vals: 
            newLoc = nextPosBliz(key, dir)
            newBlizs[newLoc].append(dir)

    return newBlizs

def findExit(start, end, bliz): 
    loc = set([start])
    printPretty(bliz, loc)
    min = 0
    while True: 
        min += 1
        bliz = moveBliz(bliz)
        loc = set(v for x in loc for v in getNeighbors(x, bliz))
        if end in loc:
            return min, bliz
        
    
aToB, bliz = findExit(start, end, bliz)
bToA, bliz = findExit(end, start, bliz)
aTob2, bliz = findExit(start, end, bliz)
print(aToB + bToA + aTob2)

