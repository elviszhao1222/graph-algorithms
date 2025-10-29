def solve_maze_dfs(maze, start, end):
    """
    使用深度优先搜索 (DFS) 解决迷宫问题。

    参数:
    maze (list[list[int]]): 二维迷宫，0表示可通行，1表示墙。
    start (tuple[int, int]): 起始坐标 (行, 列)。
    end (tuple[int, int]): 终点坐标 (行, 列)。

    返回值:
    list[tuple[int, int]] or None: 如果找到路径，返回路径坐标列表；否则返回None。
    """

    rows, cols = len(maze), len(maze[0])
    path = []  # 存储路径
    visited = set()  # 存储已访问的坐标

    def dfs(row, col):
        """
        递归的DFS函数。
        """
        # 1. 边界条件：超出边界，是墙，或者已经访问过
        if (
            row < 0
            or row >= rows
            or col < 0
            or col >= cols
            or maze[row][col] == 1
            or (row, col) in visited
        ):
            return False  # 搜索失败

        # 2. 找到终点
        if (row, col) == end:
            path.append((row, col))
            return True  # 搜索成功

        # 3. 标记为已访问
        visited.add((row, col))
        path.append((row, col))

        # 4. 递归搜索四个方向
        if (
            dfs(row + 1, col)  # 向下
            or dfs(row - 1, col)  # 向上
            or dfs(row, col + 1)  # 向右
            or dfs(row, col - 1)  # 向左
        ):
            return True  # 找到路径

        # 5. 如果四个方向都搜索失败，回溯，从路径中移除当前坐标
        path.pop()
        return False  # 搜索失败

    # 调用DFS函数
    if dfs(start[0], start[1]):
        return path
    else:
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
path = solve_maze_dfs(maze, start, end)

# 打印结果
if path:
    print("找到路径:", path)
else:
    print("未找到路径。")

