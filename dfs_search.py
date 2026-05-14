"""
  Task Four – Search and Optimization
  PART 2 : DEPTH-FIRST SEARCH (DFS)

  Graph used:
       A
      / \
     B   C
    / \   \
   D   E   F
       |
       G   ← GOAL
"""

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
def dfs(graph: dict, start: str, goal: str) -> list | None:
    """
    Perform Depth-First Search from start to goal (recursive).

    Parameters
    graph : adjacency-list dict  { node: [neighbours] }
    start : starting node label
    goal  : target node label

    Returns
    list – path from start to goal, or None if unreachable
    """

    
    print("  DEPTH-FIRST SEARCH (DFS)")
    
    print(f"  Start : {start}   |   Goal : {goal}\n")

    visited = set()          # nodes already explored
    step_counter = [1]       # list so the inner function can mutate it

    def _recurse(node: str, path: list) -> list | None:
        """
        Recursive helper – dives into each branch fully before
        backtracking (LIFO behaviour via the call stack).
        """
        visited.add(node)    # mark node explored on arrival

        print(f"  Step {step_counter[0]:>2} | Visit   : {node:<4} | "
              f"Path so far : {' → '.join(path)}")
        step_counter[0] += 1

        #Goal check 
        if node == goal:
            print(f"\n  GOAL '{goal}' reached in "
                  f"{step_counter[0] - 1} steps!")
            print(f"  Solution path : {' → '.join(path)}")
            print(f"  Path length   : {len(path) - 1} edge(s)\n")
            return path
        # Dive into each unvisited neighbour (deepest branch first)
        for neighbour in graph[node]:
            if neighbour not in visited:
                print(f"           │  Dive → {neighbour}")
                result = _recurse(neighbour, path + [neighbour])
                if result is not None:
                    return result           # goal found – unwind call stack
                # Entire subtree exhausted → backtrack to current node
                print(f"           │  Backtrack ← {neighbour} → back to {node}")
        return None     # goal not in this subtree
    # Kick off recursion from the start node
    outcome = _recurse(start, [start])

    if outcome is None:
        print(f"\n  ✗ Goal '{goal}' is NOT reachable from '{start}'.\n")

    return outcome
#  MAIN FUNCTION

def main():
    
    print("#  DFS – GRAPH SEARCH")
    print("#  Nodes : A B C D E F G")
    print("#  Edges : A→B, A→C, B→D, B→E, C→F, E→G")
    dfs(GRAPH, start='A', goal='G')

if __name__ == "__main__":
    main()
