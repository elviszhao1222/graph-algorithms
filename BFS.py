import collections

def solve_maze_bfs(maze, start, end):
    """
    使用广度优先搜索 (BFS) 解决迷宫问题。

    参数:
    maze (list[list[int]]): 二维迷宫，0表示可通行，1表示墙。
    start (tuple[int, int]): 起始坐标 (行, 列)。
    end (tuple[int, int]): 终点坐标 (行, 列)。

    返回值:
    list[tuple[int, int]] or None: 如果找到路径，返回路径坐标列表；否则返回None。
    """
    rows, cols = len(maze), len(maze[0])
    queue = collections.deque([(start, [start])])  # 队列存储 (当前位置, 路径)
    visited = set()  # 存储已访问的坐标

    while queue:
        (row, col), path = queue.popleft()

        # 1. 检查是否到达终点
        if (row, col) == end:
            return path

        # 2. 标记为已访问
        visited.add((row, col))

        # 3. 探索四个方向的邻居  
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            new_row, new_col = row + dr, col + dc

            # 4. 检查邻居是否有效
            if (
                0 <= new_row < rows
                and 0 <= new_col < cols
                and maze[new_row][new_col] == 0
                and (new_row, new_col) not in visited
            ):
                new_path = path + [(new_row, new_col)]  # 扩展路径
                queue.append(((new_row, new_col), new_path))  # 加入队列

    # 未找到路径
    return None


# 示例迷宫
maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
]

start = (0, 0)
end = (4, 4)

# 解决迷宫
path = solve_maze_bfs(maze, start, end)

# 打印结果
if path:
    print("找到路径:", path)
else:
    print("未找到路径。")
