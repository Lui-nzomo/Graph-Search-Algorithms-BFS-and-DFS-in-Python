

from collections import deque   # deque gives O(1) popleft for BFS queue

GRAPH = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B'],
    'E': ['B', 'H'],
    'F': ['C'],
    'G': ['C', 'I'],
    'H': ['E', 'J'],
    'I': ['G'],
    'J': ['H'],          
}



def bfs(graph: dict, start: str, goal: str) -> list | None:
    """
    Perform Breadth-First Search on `graph`.

    Parameters
    ----------
    graph : dict  – adjacency list  {node: [neighbors]}
    start : str   – initial / source node
    goal  : str   – target node to reach

    Returns
    -------
    list  – ordered path from start → goal, or None if unreachable.
    """

    # ── 1. Guard: trivial case where start IS the goal ──────────
    if start == goal:
        return [start]

    # ── 2. Queue stores complete PATHS, not just single nodes ───
    #       Each entry is a list representing the route so far.
    queue = deque([[start]])

    # ── 3. Visited set prevents revisiting nodes (avoids cycles) ─
    visited = {start}

    print("\n  [BFS] Exploration order:")

    # ── 4. Main BFS loop 
    while queue:

        # 4a. Dequeue the next path to examine (FIFO – leftmost)
        current_path = queue.popleft()

        # 4b. The node we are currently at = last element of path
        current_node = current_path[-1]

        print(f"       Visiting: {current_node}  |  Path so far: {' → '.join(current_path)}")

        # 4c. Expand neighbors in the order they appear in the list
        for neighbor in graph[current_node]:

            if neighbor not in visited:
                visited.add(neighbor)               # mark before enqueuing

                new_path = current_path + [neighbor]  # build extended path

                # 4d. Goal test – return immediately when goal found
                if neighbor == goal:
                    return new_path

                queue.append(new_path)   # enqueue path for later exploration

    # ── 5. Queue exhausted without finding the goal ──────────────
    return None



def dfs(graph: dict, start: str, goal: str) -> list | None:
    """
    Perform Depth-First Search on `graph`.

    Parameters
    ----------
    graph : dict  – adjacency list  {node: [neighbors]}
    start : str   – initial / source node
    goal  : str   – target node to reach

    Returns
    -------
    list  – ordered path from start → goal, or None if unreachable.
    """

    # ── 1. Guard: trivial case
    if start == goal:
        return [start]

    # ── 2. Stack stores complete PATHS (LIFO – use a plain list) ─
    stack = [[start]]

    # ── 3. Visited set prevents infinite loops in cyclic graphs ──
    visited = {start}

    print("\n  [DFS] Exploration order:")

    # ── 4. Main DFS loop 
    while stack:

        # 4a. Pop the most-recently-added path (LIFO – rightmost)
        current_path = stack.pop()

        # 4b. Current node = last element of the popped path
        current_node = current_path[-1]

        print(f"       Visiting: {current_node}  |  Path so far: {' → '.join(current_path)}")

        # 4c. Expand neighbors (reversed so leftmost neighbor is
        #     processed first, matching natural reading order)
        for neighbor in reversed(graph[current_node]):

            if neighbor not in visited:
                visited.add(neighbor)

                new_path = current_path + [neighbor]

                # 4d. Goal test
                if neighbor == goal:
                    return new_path

                stack.append(new_path)   # push path onto stack

    # ── 5. Stack exhausted without finding the goal
    return None

#  HELPER – pretty-print the result

def print_result(algorithm: str, path: list | None, start: str, goal: str) -> None:
    """Display a formatted summary of the search result."""
    border = "=" * 52
    print(f"\n  {border}")
    print(f"  ALGORITHM : {algorithm}")
    print(f"  Start     : {start}   |   Goal : {goal}")
    print(f"  {border}")
    if path:
        print(f"  ✔ Path found  ({len(path) - 1} step(s))")
        print(f"  Route : {' → '.join(path)}")
    else:
        print(f"  ✘ No path exists from '{start}' to '{goal}'")
    print(f"  {border}\n")

#  MAIN – run both algorithms on the same query


if __name__ == "__main__":

    START = 'A'   # ← change to test different start nodes
    GOAL  = 'J'   # ← change to test different goal  nodes

    print("\n" + "=" * 52)
    print("  GRAPH SEARCH DEMO  –  BFS  vs  DFS")
    print("=" * 52)
    print(f"\n  Graph nodes : {list(GRAPH.keys())}")
    print(f"  Searching   : {START}  →  {GOAL}")

    # ── Run BFS 
    bfs_path = bfs(GRAPH, START, GOAL)
    print_result("Breadth-First Search (BFS)", bfs_path, START, GOAL)

    # ── Run DFS 
    dfs_path = dfs(GRAPH, START, GOAL)
    print_result("Depth-First Search  (DFS)", dfs_path, START, GOAL)

    # ── Side-by-side comparison
    print("  COMPARISON")
    print("  " + "-" * 40)
    if bfs_path:
        print(f"  BFS path length : {len(bfs_path) - 1} steps  →  {' → '.join(bfs_path)}")
    if dfs_path:
        print(f"  DFS path length : {len(dfs_path) - 1} steps  →  {' → '.join(dfs_path)}")
    print()