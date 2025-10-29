import collections
import heapq

def solve_maze_dfs_optimized(maze, start, end):
    """
    使用深度优先搜索 (DFS) 解决迷宫问题，进行优化。

    参数:
    maze (list[list[int]]): 二维迷宫，0表示可通行，1表示墙。
    start (tuple[int, int]): 起始坐标 (行, 列)。
    end (tuple[int, int]): 终点坐标 (行, 列)。

    返回值:
    list[tuple[int, int]] or None: 如果找到路径，返回路径坐标列表；否则返回None。
    """

    rows, cols = len(maze), len(maze[0])
    path = collections.deque()  # 使用deque存储路径
    visited = set()  # 存储已访问的坐标

    def heuristic(row, col):
        """
        计算当前位置到终点的曼哈顿距离。
        """
        return abs(row - end[0]) + abs(col - end[1])

    def get_neighbors(row, col):
        """
        获取当前位置的有效邻居，并按到终点的距离排序。
        """
        neighbors = []
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < rows and 0 <= new_col < cols and maze[new_row][new_col] == 0:
                neighbors.append((new_row, new_col))
        # 按到终点的距离排序，优先探索更近的邻居
        return sorted(neighbors, key=lambda x: heuristic(x[0], x[1])) # 修复后的地方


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

        # 4. 递归搜索四个方向, 优先探索距离终点更近的邻居
        for new_row, new_col in get_neighbors(row, col):
            if dfs(new_row, new_col):
                return True

        # 5. 如果所有方向都搜索失败，回溯，从路径中移除当前坐标
        path.pop()
        return False  # 搜索失败

    # 调用DFS函数
    if dfs(start[0], start[1]):
        return list(path) # 返回list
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
path = solve_maze_dfs_optimized(maze, start, end)

# 打印结果
if path:
    print("找到路径:", path)
else:
    print("未找到路径。")
