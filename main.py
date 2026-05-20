from graph_loader import GraphLoader
from bfs_module import BFS
from dfs_module import DFS

graph = GraphLoader.load_graph("grid_data.txt")

fault_node = "S18"
depot = "S1"

print("\n=== BFS SHORTEST PATH ===")

path = BFS.shortest_path(graph, depot, fault_node)

print(" -> ".join(path))
print("Hop Count:", len(path)-1)

print("\n=== DFS AFFECTED ZONES ===")

zones = DFS.affected_zones(graph, fault_node)

print(zones)