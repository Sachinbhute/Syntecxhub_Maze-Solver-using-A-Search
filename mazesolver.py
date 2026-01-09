from pyamaze import maze

def heuristic(cel1,cel2):
    x1, x2 = cel1
    y1, y2 = cel2

    return abs(x2-x1) + abs(y2-y1)


m = maze(5,5)
m.CreateMaze()
m.run()
