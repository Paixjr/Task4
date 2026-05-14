"""
  Task Four – Search and Optimization
  PART 1 : BREADTH-FIRST SEARCH (BFS)
  Graph used:
       A
      / \
     B   C
    / \   \
   D   E   F
       |
       G   ← GOAL
"""

from collections import deque   # deque gives O(1) pops from the left
#  GRAPH DEFINITION
#  Adjacency list  { node: [neighbours] }
GRAPH = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': [],
}
#  BREADTH-FIRST SEARCH
def bfs(graph: dict, start: str, goal: str) -> list | None:
    """
    Perform Breadth-First Search from start to goal.
    Parameters
    graph : adjacency-list dict  { node: [neighbours] }
    start : starting node label
    goal  : target node label
    Returns
  
    list – path from start to goal, or None if unreachable
    """
    print("  BREADTH-FIRST SEARCH (BFS)")
    print(f"  Start : {start}   |   Goal : {goal}\n")

    # --- Initialisation ---
    # Queue stores (current_node, path_so_far) pairs.
    # Seed it with the start node and a one-element path.
    queue = deque([(start, [start])])

    # visited prevents re-exploring nodes we have already seen.
    visited = set()
    visited.add(start)

    step = 1

    # --- Main BFS loop ---
    while queue:
        # Dequeue from the FRONT → shallowest (oldest) node first (FIFO)
        current_node, path = queue.popleft()

        print(f"  Step {step:>2} | Dequeue : {current_node:<4} | "
              f"Path so far : {' → '.join(path)}")

        #Goal check
        if current_node == goal:
            print(f"\n  GOAL '{goal}' reached in {step} steps!")
            print(f"  Solution path : {' → '.join(path)}")
            print(f"  Path length   : {len(path) - 1} edge(s)\n")
            return path
        # Enqueue all unvisited neighbours
        for neighbour in graph[current_node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, path + [neighbour]))
                print(f"           │  Enqueue : {neighbour}")
        step += 1
    print(f"\n  ✗ Goal '{goal}' is NOT reachable from '{start}'.\n")
    return None
#  MAIN
def main():
    print("#  BFS – GRAPH SEARCH")
    print("#  Nodes : A B C D E F G")
    print("#  Edges : A→B, A→C, B→D, B→E, C→F, E→G")
    
    bfs(GRAPH, start='A', goal='G')

if __name__ == "__main__":
    main()
