import random
import heapq

# -----------------------------
# Generate Random Map
# -----------------------------

NUM_CITIES = 5
CITY_NAMES = [f"City{i + 1}" for i in range(NUM_CITIES)]

# Graph represented as adjacency list
graph = {city: {} for city in CITY_NAMES}

# Ensure the graph is connected by creating a chain
for i in range(NUM_CITIES - 1):
    distance = random.randint(5, 30)
    graph[CITY_NAMES[i]][CITY_NAMES[i + 1]] = distance
    graph[CITY_NAMES[i + 1]][CITY_NAMES[i]] = distance

# Add some extra random roads
extra_roads = random.randint(2, 4)

for _ in range(extra_roads):
    city1, city2 = random.sample(CITY_NAMES, 2)
    if city2 not in graph[city1]:
        distance = random.randint(5, 30)
        graph[city1][city2] = distance
        graph[city2][city1] = distance

# -----------------------------
# Display Map
# -----------------------------

print("Generated Map:\n")
for city in CITY_NAMES:
    print(f"{city}:")
    for neighbor, dist in graph[city].items():
        print(f"   -> {neighbor} ({dist} km)")
    print()

# -----------------------------
# Bidirectional Dijkstra
# -----------------------------

def bidirectional_dijkstra(graph, start, goal):
    if start == goal:
        return [start], 0

    # Forward search
    forward_dist = {start: 0}
    forward_parent = {start: None}
    forward_pq = [(0, start)]
    forward_visited = set()

    # Backward search
    backward_dist = {goal: 0}
    backward_parent = {goal: None}
    backward_pq = [(0, goal)]
    backward_visited = set()

    meeting_node = None
    best_distance = float('inf')

    while forward_pq and backward_pq:

        # Forward step
        if forward_pq:
            dist_u, u = heapq.heappop(forward_pq)

            if u not in forward_visited:
                forward_visited.add(u)

                if u in backward_visited:
                    total = forward_dist[u] + backward_dist[u]
                    if total < best_distance:
                        best_distance = total
                        meeting_node = u

                for neighbor, weight in graph[u].items():
                    new_dist = forward_dist[u] + weight
                    if neighbor not in forward_dist or new_dist < forward_dist[neighbor]:
                        forward_dist[neighbor] = new_dist
                        forward_parent[neighbor] = u
                        heapq.heappush(forward_pq, (new_dist, neighbor))

        # Backward step
        if backward_pq:
            dist_u, u = heapq.heappop(backward_pq)

            if u not in backward_visited:
                backward_visited.add(u)

                if u in forward_visited:
                    total = forward_dist[u] + backward_dist[u]
                    if total < best_distance:
                        best_distance = total
                        meeting_node = u

                for neighbor, weight in graph[u].items():
                    new_dist = backward_dist[u] + weight
                    if neighbor not in backward_dist or new_dist < backward_dist[neighbor]:
                        backward_dist[neighbor] = new_dist
                        backward_parent[neighbor] = u
                        heapq.heappush(backward_pq, (new_dist, neighbor))

    if meeting_node is None:
        return None, float('inf')

    # Reconstruct forward path
    path_forward = []
    node = meeting_node
    while node is not None:
        path_forward.append(node)
        node = forward_parent[node]
    path_forward.reverse()

    # Reconstruct backward path
    path_backward = []
    node = backward_parent[meeting_node]
    while node is not None:
        path_backward.append(node)
        node = backward_parent[node]

    full_path = path_forward + path_backward

    return full_path, best_distance


# -----------------------------
# User Input
# -----------------------------

print("Available Cities:")
for city in CITY_NAMES:
    print("-", city)

start = input("\nEnter starting city: ").strip()
goal = input("Enter destination city: ").strip()

if start not in CITY_NAMES or goal not in CITY_NAMES:
    print("\nInvalid city name.")
else:
    path, distance = bidirectional_dijkstra(graph, start, goal)

    if path is None:
        print("\nNo path found.")
    else:
        print("\nShortest Path:")
        print(" -> ".join(path))
        print(f"Total Distance: {distance} km")