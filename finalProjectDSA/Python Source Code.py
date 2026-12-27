"""Municipality Route Finder - simplified fictional Laoang graph."""
from collections import deque

# Undirected, unweighted graph. Connections are illustrative, not actual roads.
GRAPH = {
    'Municipal Hall': ['Town Plaza', 'Public Market'],
    'Town Plaza': ['Municipal Hall', 'Church', 'Library'],
    'Public Market': ['Municipal Hall', 'Transport Terminal', 'Health Center'],
    'Church': ['Town Plaza', 'Elementary School'],
    'Library': ['Town Plaza', 'High School', 'Community Center'],
    'Transport Terminal': ['Public Market', 'Bridge', 'Police Station'],
    'Health Center': ['Public Market', 'Hospital'],
    'Elementary School': ['Church', 'High School'],
    'High School': ['Elementary School', 'Library', 'Sports Complex'],
    'Community Center': ['Library', 'Sports Complex'],
    'Bridge': ['Transport Terminal', 'Riverside Park'],
    'Police Station': ['Transport Terminal', 'Hospital'],
    'Hospital': ['Health Center', 'Police Station'],
    'Sports Complex': ['High School', 'Community Center', 'Riverside Park'],
    'Riverside Park': ['Bridge', 'Sports Complex'],
    'Island Viewpoint': []  # Deliberately disconnected to demonstrate no-route handling.
}


def bfs(graph, start, destination):
    queue = deque([[start]])
    visited = {start}
    while queue:
        path = queue.popleft()
        current = path[-1]
        if current == destination:
            return path
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])
    return None


def dfs(graph, start, destination):
    stack = [[start]]
    visited = set()
    while stack:
        path = stack.pop()
        current = path[-1]
        if current == destination:
            return path
        if current in visited:
            continue
        visited.add(current)
        for neighbor in graph[current]:
            if neighbor not in visited:
                stack.append(path + [neighbor])
    return None


def choose_location(prompt, locations):
    answer = input(prompt).strip()
    if answer.isdigit() and 1 <= int(answer) <= len(locations):
        return locations[int(answer) - 1]
    for location in locations:
        if location.casefold() == answer.casefold():
            return location
    return None


def main():
    locations = list(GRAPH)
    while True:
        print('\n=== LAOANG MUNICIPALITY ROUTE FINDER ===')
        print('(Illustrative map; not for real navigation)')
        for i, location in enumerate(locations, 1):
            print(f'{i:2}. {location}')
        print('Enter a number or exact location name. Enter Q to quit at the menu.')
        start_input = input('\nStarting location (Q to quit): ').strip()
        if start_input.casefold() == 'q':
            break
        start = next((loc for loc in locations if loc.casefold() == start_input.casefold()), None)
        if start_input.isdigit() and 1 <= int(start_input) <= len(locations):
            start = locations[int(start_input) - 1]
        if start is None:
            print('Unknown starting location. Please choose from the list.')
            continue
        destination = choose_location('Destination: ', locations)
        if destination is None:
            print('Unknown destination. Please choose from the list.')
            continue
        choice = input('Algorithm (1 = BFS, 2 = DFS): ').strip()
        if choice not in ('1', '2'):
            print('Invalid algorithm. Enter 1 or 2.')
            continue
        path = bfs(GRAPH, start, destination) if choice == '1' else dfs(GRAPH, start, destination)
        print('\nAlgorithm:', 'BFS' if choice == '1' else 'DFS')
        if path:
            print('Route found:', ' -> '.join(path))
            print('Connections traveled:', len(path) - 1)
        else:
            print(f'No route exists between {start} and {destination}.')


if __name__ == '__main__':
    main()
