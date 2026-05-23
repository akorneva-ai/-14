N = int(input())
M = int(input())

roads = {}

for _ in range(M):
    city1, city2, distance = input().split()
    distance = int(distance)

    if city1 not in roads:
        roads[city1] = {}
    if city2 not in roads:
        roads[city2] = {}

    roads[city1][city2] = distance
    roads[city2][city1] = distance

start, finish = input().split()

distances = {}

for city in roads:
    distances[city] = float("inf")

distances[start] = 0

visited = set()

while len(visited) < len(roads):
    current_city = None

    for city in roads:
        if city not in visited:
            if current_city is None or distances[city] < distances[current_city]:
                current_city = city

    if current_city is None:
        break

    visited.add(current_city)

    for neighbor in roads[current_city]:
        new_distance = distances[current_city] + roads[current_city][neighbor]

        if new_distance < distances[neighbor]:
            distances[neighbor] = new_distance

print(distances[finish])