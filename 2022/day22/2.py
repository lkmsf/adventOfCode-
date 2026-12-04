from collections import Counter, defaultdict
from itertools import combinations, chain, accumulate
import numpy as np
import re
import statistics
import math
from copy import deepcopy
import sys
sys.path.append(".."); import util

inputFile = "diffTest.in" if len(sys.argv) > 1 else "data.in"

with open(inputFile) as f:
    inp = f.read()
    inpM, instructions = inp.split("\n\n")

maze = [] 
for line in inpM.splitlines():
    maze.append(list(line))

steps = re.findall(r"R|L|(?:\d+)", instructions)

sideLen = 0
for v in maze[0]: 
    if v in [".", "#"]: break
    sideLen += 1

sides = []

for i in range(4): 
    currL = []
    for j in range(3): 
        iStart = i * sideLen
        jStart = j * sideLen
        curr = np.array([x[jStart: jStart + sideLen] for x in maze[iStart: iStart + sideLen]])
        currL.append(curr)
    sides.append(currL)

FRONT = sides[1][1]
TOP = sides[0][1]
RIGHT = sides[0][2]
BOT = sides[2][1]
LEFT = sides[2][0]
BACK = sides[3][0]

names = ["front", "top", "right", "bot", "left", "back"]
sides = [FRONT, TOP, RIGHT, BOT, LEFT, BACK]
sides = [np.array(x) for x in sides]
x = sides[0]
assert(x is not None for x in sides)

D = util.DIR
front = {D.top: ("top", 0), D.bot: ("bot", 0),    D.left: ("left", 3), D.right: ("right", 3)}
top =   {D.top: ("top", 1), D.bot: ("front", 0),  D.left: ("left", 2), D.right: ("right", 0)}

bot =   {D.top: ("TOP", 1), D.bot: ("front", 0),  D.left: ("left", 2), D.right: ("right", 0)}
bot =   {D.top: TOP,           D.bot: BOT,   D.left: np.rot90(LEFT, 3), D.right: np.rot90(RIGHT, 3)}

back =  {D.top: TOP,           D.bot: BOT,   D.left: np.rot90(LEFT, 3), D.right: np.rot90(RIGHT, 3)}
right = {D.top: TOP,           D.bot: BOT,   D.left: np.rot90(LEFT, 3), D.right: np.rot90(RIGHT, 3)}
left =  {D.top: TOP,           D.bot: BOT,   D.left: np.rot90(LEFT, 3), D.right: np.rot90(RIGHT, 3)}

assert(False)
def rowBeg(y): 
    for i, x in enumerate(maze[y]):
        if x != " ":
            return i
    return None

def rowEnd(y): 
    for i in reversed(range(len(maze[y]))):
        x = maze[y][i]
        if x != ' ':
            return i
    return None

def colBeg(x): 
    for y in range(len(maze)):
        vals = maze[y]
        if x in range(len(vals)) and vals[x] != ' ':
            return y
    return None

def colEnd(x): 
    for y in range(len(maze) - 1, -1, -1):
        vals = maze[y]
        if x in range(len(vals)) and vals[x] != ' ':
            return y
    return None

facing = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}
def nextLoc(ix, iy, face):
    dx, dy = facing[face]
    x, y = ix + dx, iy + dy
    #wrap around
    if dx == 0: 
        if y > colEnd(x):
            y = colBeg(x)
        elif y < colBeg(x): 
            y = colEnd(x)
    else:
        if x > rowEnd(y):
            x = rowBeg(y) 
        elif x < rowBeg(y): 
            x = rowEnd(y) 
    if maze[y][x] == " ": 
        print(ix, iy, "->", x, y, dx, dy)
        assert(False)
    return x, y 

def move(x, y, steps, face): 
    for i in range(steps):
        nx, ny = nextLoc(x, y, face)
        # print("next : ", nx, ny)
        if maze[ny][nx] == "#":
            return x, y
        x, y = nx, ny
    return x, y

face = 0
x, y = rowBeg(0), 0
print(x, y, face)
for instr in steps: 
    print(instr)
    if instr == 'R': 
        face += 1
        if face == 4:
            face = 0
    elif instr == 'L':
        face -= 1
        if face < 0: 
            face = 3
    else:
        x, y = move(x, y, int(instr), face)
    print(x, y, face)
    print()

vals = [y+ 1, x + 1, face]
print(vals)
print(sum(a * b for a, b in zip(vals, [1000, 4, 1])))
