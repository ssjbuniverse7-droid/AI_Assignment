import random
import heapq

# -----------------------------
# Generate Random Map
# -----------------------------

NUM_CITIES = 5
cities = [f"City{i+1}" for i in range(NUM_CITIES)]

# Adjacency list
map = {city: {} for city in cities}

# Create a connected graph (chain)
for i in range(NUM_CITIES - 1):
    distance = random.randint(5, 30)
    map[cities[i]][cities[i + 1]] = distance
    map[cities[i + 1]][cities[i]] = distance

# Add extra random roads
extra_roads = random.randint(2, 4)

for _ in range(extra_roads):
    city1, city2 = random.sample(cities, 2)

    if city2 not in map[city1]:
        distance = random.randint(5, 30)
        map[city1][city2] = distance
        map[city2][city1] = distance

# -----------------------------
# Display the Map
# -----------------------------

print("\nGenerated Map:\n")

for city in cities:
    print(f"{city}:")
    for neighbor, dist in map[city].items():
        print(f"  -> {neighbor} ({dist} km)")
    print()

# -----------------------------
# Standard Dijkstra Algorithm
# -----------------------------

def dijkstra(map, start, goal):

    # Distance from start to each city
    distances = {city: float('inf') for city in map}
    distances[start] = 0

    # To reconstruct the path
    previous = {city: None for city in map}

    # Priority queue (distance, city)
    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_city = heapq.heappop(priority_queue)

        # Ignore outdated entries
        if current_distance > distances[current_city]:
            continue

        # Stop if destination reached
        if current_city == goal:
            break

        # Check neighboring cities
        for neighbor, weight in map[current_city].items():

            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_city
                heapq.heappush(priority_queue, (distance, neighbor))

    # Reconstruct shortest path
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if path[0] != start:
        return None, float('inf')

    return path, distances[goal]

# -----------------------------
# User Input
# -----------------------------

print("Available Cities:")
for city in cities:
    print("-", city)

start = input("\nEnter starting city: ").strip()
goal = input("Enter destination city: ").strip()

if start not in cities or goal not in cities:
    print("\nInvalid city name.")
else:
    path, distance = dijkstra(map, start, goal)

    if path is None:
        print("\nNo path exists between the selected cities.")
    else:
        print("\nShortest Path:")
        print(" -> ".join(path))
        print(f"Total Distance: {distance} km") 