# Laoang Municipality Route Finder

## Project overview
A Python console application demonstrating graph traversal through a **fictional, simplified** model inspired by Laoang, Northern Samar. The locations are illustrative labels; the edges do **not** represent verified streets or walking routes. Do not use this program for real-world navigation.

## Requirements
- Python 3.8 or later; no external packages required.

## Run
1. Download `route_finder.py`.
2. Open a terminal in the file's folder.
3. Run `python route_finder.py` (or `python3 route_finder.py`).
4. Select start and destination by number or name, then choose BFS (1) or DFS (2).
5. Enter Q at the starting-location prompt to exit.

## Graph representation
The `GRAPH` dictionary is an adjacency list for an undirected, unweighted graph. Each key is a location (node), and each list contains its directly connected neighbors (edges). There are **16 nodes**. `Island Viewpoint` is intentionally isolated so a no-route case can be demonstrated. The connections are illustrative assumptions.

## Algorithms
- **BFS (breadth-first search):** Uses a FIFO queue, explores neighboring nodes layer by layer, and finds a route with the fewest edges in this unweighted graph.
- **DFS (depth-first search):** Uses a LIFO stack to explore deeper branches first. It finds a valid route if one exists but does not guarantee the fewest edges.
- Both algorithms are implemented directly in Python without a pathfinding library.

## Example runs
### BFS
Start: `Municipal Hall` | Destination: `Library` | Algorithm: `1`

```text
Algorithm: BFS
Route found: Municipal Hall -> Town Plaza -> Library
Connections traveled: 2
```

### DFS
Start: `Municipal Hall` | Destination: `Library` | Algorithm: `2`

The program prints a valid route. Exact DFS order depends on adjacency-list order.

### No route
Start: `Municipal Hall` | Destination: `Island Viewpoint` | Algorithm: `1`

```text
Algorithm: BFS
No route exists between Municipal Hall and Island Viewpoint.
```

### Invalid input
An unknown starting or destination name prints an error and returns to the menu. Invalid algorithm selection also prints an error.

## Testing
Run `python test_route_finder.py` to check graph symmetry, BFS and DFS routes, shortest-path behavior for BFS, unreachable nodes, and same-start-and-end routes.

## Team contributions (complete with real names and commits)
| Member | Responsibility | GitHub commit / link |
| --- | --- | --- |
| Member 1: [Name] | Graph design and map assumptions | [Add commit] |
| Member 2: [Name] | BFS and DFS implementation | [Add commit] |
| Member 3: [Name] | Console interface and validation | [Add commit] |
| Member 4: [Name] | Tests, README, demonstration | [Add commit] |

Every member should review the entire application and make meaningful commits to the shared repository. Replace placeholders with actual contributions, not just assigned roles.

## GitHub submission
Upload `route_finder.py`, `test_route_finder.py`, `README.md`, and `graph_data.csv` to your team's GitHub repository, then submit the repository URL using your class's designated method.
