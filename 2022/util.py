# row, col
class DIR():
    curr = (0, 0)
    left = (0, -1)
    topLeft = (-1, -1)
    top = (-1, 0)
    topRight = (-1, 1)
    botLeft = (1, -1) 
    bot = (1, 0)
    botRight = (1, 1)
    right = (0, 1)

dDir4 = [DIR.left, DIR.right, DIR.top, DIR.bot]
dDir8 = [DIR.left, DIR.right, DIR.top, DIR.bot, DIR.topLeft, DIR.topRight, DIR.botLeft, DIR.botRight]

sumByElem = lambda l1, l2: tuple(a + b for a, b in zip(l1, l2))

def getNeighbors(curr, rowRange = (None, None), colRange = (None, None), keep = None, dirs = 4, log = False):
    if log: print("current: ", curr)
    dirs = dDir4 if dirs == 4 else dDir8 if dirs == 8 else dirs
    if type(dirs) is int: assert(False)

    locs = [sumByElem(curr, d) for d in dirs]
    if log: print("     possible locations:     ", locs)

    if any([x is not None for x in rowRange + colRange]):
        inRange = lambda v, rang: ((rang[0] is None) or (v >= rang[0])) and ((rang[1] is None) or (v < rang[1]))
        locs = [x for x in locs if inRange(x[0], rowRange) and inRange(x[1], colRange)]
        if log: print("     locations in range:     ", locs)

    if keep:
        locs = [x for x in locs if keep(x)]
        if log: print("     filtered out locations: ", locs)
        
    return locs

def wrapPoint(curr, rowRange = (None, None), colRange = (None, None)):
    r, c = curr
    if rowRange[0] is not None and r <  rowRange[0]: r = rowRange[1] - 1
    if rowRange[1] is not None and r >= rowRange[1]: r = rowRange[0]
    if colRange[0] is not None and c <  colRange[0]: c = colRange[1] - 1
    if colRange[1] is not None and c >= colRange[1]: c = colRange[0]
    return (r, c)


def printFromPoints(points = None, rowRange = (None, None), colRange = (None, None), printChar = None):
    assert(points is not None or printChar is not None)
    minR, maxR, minC, maxC = *rowRange, *colRange
    if minR is None or maxR is None: 
        assert(points is not None)
        rs = [x[0] for x in points]
        minR = rowRange[0] if rowRange[0] is not None else min(rs)
        maxR = rowRange[1] if rowRange[1] is not None else max(rs) + 1
    if minC is None or maxC is None:
        assert(points is not None)
        cs = [x[1] for x in points]
        minC = colRange[0] if colRange[0] is not None else min(cs)
        maxC = colRange[1] if colRange[1] is not None else max(cs) + 1

    if printChar is None:
        printChar = lambda x: "#" if x in points else "."
    
    for r in range(minR, maxR): 
        for c in range(minC, maxC): 
            print(printChar((r, c)), end = "")
        print()
    print()