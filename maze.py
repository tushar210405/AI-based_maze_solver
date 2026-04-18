import heapq
import random
import time

# ANSI color codes
RESET  = "\033[0m"
BOLD   = "\033[1m"
WALL   = "\033[48;5;235m  \033[0m"          # dark gray block
OPEN   = "\033[48;5;255m  \033[0m"          # white block
PATH   = "\033[48;5;78m  \033[0m"           # green block
START  = "\033[48;5;33m S\033[0m"           # blue  + S
GOAL   = "\033[48;5;208m G\033[0m"          # orange + G

BORDER_H = "─"
BORDER_V = "│"
TL, TR, BL, BR = "╭", "╮", "╰", "╯"


class MazeSolver:
    def __init__(self, maze):
        self.maze = maze
        self.rows = len(maze)
        self.cols = len(maze[0])
        self.start = (0, 0)
        self.goal  = (self.rows - 1, self.cols - 1)

    def get_neighbors(self, node):
        r, c = node
        neighbors = []
        if r > 0             and not self.maze[r-1][c]: neighbors.append((r-1, c))
        if r < self.rows - 1 and not self.maze[r+1][c]: neighbors.append((r+1, c))
        if c > 0             and not self.maze[r][c-1]: neighbors.append((r, c-1))
        if c < self.cols - 1 and not self.maze[r][c+1]: neighbors.append((r, c+1))
        return neighbors

    def heuristic(self, node):
        return abs(node[0] - self.goal[0]) + abs(node[1] - self.goal[1])

    def solve(self):
        open_set  = []
        closed_set = set()
        came_from  = {}
        g_score    = {self.start: 0}
        f_score    = {self.start: self.heuristic(self.start)}
        heapq.heappush(open_set, (f_score[self.start], self.start))

        while open_set:
            _, current = heapq.heappop(open_set)

            if current == self.goal:
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(self.start)
                return path[::-1]

            closed_set.add(current)

            for neighbor in self.get_neighbors(current):
                if neighbor in closed_set:
                    continue
                tentative_g = g_score[current] + 1
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor]   = tentative_g
                    f_score[neighbor]   = tentative_g + self.heuristic(neighbor)
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))

        return None


def _has_path(maze, rows, cols):
    from collections import deque
    q = deque([(0, 0)])
    visited = {(0, 0)}
    while q:
        r, c = q.popleft()
        if (r, c) == (rows - 1, cols - 1):
            return True
        for nr, nc in [(r-1,c),(r+1,c),(r,c-1),(r,c+1)]:
            if 0 <= nr < rows and 0 <= nc < cols and not maze[nr][nc] and (nr,nc) not in visited:
                visited.add((nr, nc))
                q.append((nr, nc))
    return False


def generate_random_maze(rows, cols, obstacle_probability):
    while True:
        maze = [[random.random() < obstacle_probability for _ in range(cols)]
                for _ in range(rows)]
        maze[0][0]           = False  # ensure start is open
        maze[rows-1][cols-1] = False  # ensure goal  is open
        if _has_path(maze, rows, cols):
            return maze


def render_maze(maze, path=None):
    rows = len(maze)
    cols = len(maze[0])
    path_set = set(path) if path else set()

    top    = TL + BORDER_H * (cols * 2) + TR
    bottom = BL + BORDER_H * (cols * 2) + BR

    print(top)
    for r in range(rows):
        row_str = BORDER_V
        for c in range(cols):
            if   (r, c) == (0, 0):           row_str += START
            elif (r, c) == (rows-1, cols-1):  row_str += GOAL
            elif maze[r][c]:                  row_str += WALL
            elif (r, c) in path_set:          row_str += PATH
            else:                             row_str += OPEN
        row_str += BORDER_V
        print(row_str)
    print(bottom)


def print_stats(path, rows, cols):
    total_cells = rows * cols
    if path:
        print(f"\n  {BOLD}Result   :{RESET} Path found ✓")
        print(f"  {BOLD}Steps    :{RESET} {len(path) - 1}")
        print(f"  {BOLD}Grid     :{RESET} {rows} × {cols}  ({total_cells} cells)")
    else:
        print(f"\n  {BOLD}Result   :{RESET} No path found ✗")
        print(f"  {BOLD}Grid     :{RESET} {rows} × {cols}  ({total_cells} cells)")


def main():
    rows                = 12
    cols                = 12
    obstacle_probability = 0.20


    maze = generate_random_maze(rows, cols, obstacle_probability)

    print(f"\n  {BOLD}MAZE SOLVER  —  A* Algorithm{RESET}\n")
    print(f"  {BOLD}Maze ({rows}×{cols}):{RESET}\n")
    render_maze(maze)

    solver = MazeSolver(maze)
    path   = solver.solve()

    if path:
        print(f"\n  {BOLD}Solution:{RESET}\n")
        render_maze(maze, path)

    print_stats(path, rows, cols)
    print()


if __name__ == "__main__":
    main()