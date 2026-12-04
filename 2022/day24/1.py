from collections import Counter, defaultdict, deque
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
minR, maxR, minC, maxC = 1, len(inp) - 2, 1, len(inp[0]) - 2
print(minR, maxR, minC, maxC)
print(minR, maxR, minC, maxC)
start = (0, [i for i, v in enumerate(inp[0]) if v == "."][0])
end = (len(inp) - 1, [i for i, v in enumerate(inp[-1]) if v == "."][0])

symToDir = {"<": util.DIR.left, ">": util.DIR.right, "^": util.DIR.top, "v": util.DIR.bot}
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
    def charPrint(x):
        r, c = x
        char = "."
        if (r, c) in blizs:
            curr = blizs[(r, c)]
            char = len(curr) if len(curr) > 1 else dirToSym[curr[0]]
        if (r, c) in locs: 
            char = "E"
        return char
    util.printFromPoints(printChar=charPrint, rowRange=(0, 6), colRange=(0, 8))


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
            newLoc = util.sumByElem(key, dir)
            newLoc = util.wrapPoint(newLoc, (minR, maxR + 1), (minC, maxC + 1))
            newBlizs[newLoc].append(dir)

    return newBlizs

def findExit(start, bliz): 
    loc = set([start])
    printPretty(bliz, loc)
    min = 0
    while True: 
        min += 1
        bliz = moveBliz(bliz)
        loc = set(v for x in loc for v in util.getNeighbors(x, keep = lambda b: b in valid and b not in bliz, dirs = util.dDir4 + [util.DIR.curr]))
        if end in loc:
            return min
        
    
answer = findExit(start, bliz)
print(answer)

