from pyamaze import maze, agent
from queue import PriorityQueue


def a_star(m):
    start = (m.rows, m.cols)
    goal = (1, 1)

    g_score = {cell: float('inf') for cell in m.grid}
    g_score[start] = 0

    f_score = {cell: float('inf') for cell in m.grid}
    f_score[start] = heuristic(start, goal)

    open_set = PriorityQueue()
    open_set.put((f_score[start], heuristic(start, goal), start))

    a_path = {}

    while not open_set.empty():
        current = open_set.get()[2]

        if current == goal:
            break

        for direction in 'ESNW':
            if m.maze_map[current][direction]:
                if direction == 'E':
                    child = (current[0], current[1] + 1)
                elif direction == 'W':
                    child = (current[0], current[1] - 1)
                elif direction == 'N':
                    child = (current[0] - 1, current[1])
                elif direction == 'S':
                    child = (current[0] + 1, current[1])

                temp_g = g_score[current] + 1
                temp_f = temp_g + heuristic(child, goal)

                if temp_f < f_score[child]:
                    g_score[child] = temp_g
                    f_score[child] = temp_f
                    open_set.put((temp_f, heuristic(child, goal), child))
                    a_path[child] = current

    path = {}
    node = goal
    while node != start:
        path[a_path[node]] = node
        node = a_path[node]

    return path


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


if __name__ == '__main__':
    m = maze(5, 5)
    m.CreateMaze()

    final_path = a_star(m)
    a = agent(m, footprints=True)
    m.tracePath({a: final_path})
    m.run()
