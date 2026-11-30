from collections import deque

def solve_maze(maze, start, goal):
    rows,cols = len(maze), len(maze[0])
    queue = deque([(start, [start])]) # Stores (current_position, path_taken)
    visited = set([start])

    # Possible robot movements: Up, Down, Left, Right
    directions = [(-1, 0), (1,0), (0,-1), (0,1)]

    while queue:
        (r,c), path = queue.popleft()

        # Check if robot reached the target
        if (r,c) == goal:
            return path

        # Explore neighboring cells
        for dr, dc in directions:
            nr, nc = r + dr, c + dc

        # Validate grid boundaries, open spaces (0), and unvisited cells
        if 0 <= nr < rows and 0 <= nc < cols:
            if maze[nr][nc] == 0 and (nr,nc) not in visited:
                visited.add((nr,nc))
                queue.append(((nr,nc), path + [(nr,nc)]))
            return None # No path found
        
def print_maze_with_path(maze, path, start, goal):
    path_set = set(path) if path else set()
    for r in range(len(maze)):
        row_str = ""
        for c in range(len(maze[0])):
            if (r,c) == start:
                row_str += "S" # Robot Start
            elif (r,c) == goal:
                row_str += "G" # Goal
            elif (r,c) in path_set:
                row_str += "*" # Robot Path
            elif maze[r][c] == 1:
                row_str += "#" # Wall / Obstacle
            else:
                row_str += "." # Open Floor
        print(row_str)

# 0 = Open Path, 1 = Obstacle/Wall
grid_maze = [,
,
,
,
,
,
]

start_pos = (0,0)
goal_pos = (5,5)

shortest_path = solve_maze(grid_maze, start_pos, goal_pos)

if shortest_path:
    print(f"Path found in {len(shortest_path) - 1} steps:")
    print_maze_with_path(grid_maze, shortest_path, start_pos, goal_pos)
else:
    print("No valid path exists.")