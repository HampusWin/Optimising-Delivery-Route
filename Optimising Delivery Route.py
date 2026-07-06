import math
import heapq

def distance(a, b):
    return math.sqrt((b[1] - a[1]) ** 2 + (b[2] - a[2]) ** 2)

def nearest_neighbour(terminal, deliveries):
    route = [terminal]
    current = terminal
    unvisited = deliveries[:]
    total = 0

    while unvisited:
        heap = []

        for stop in unvisited:
            heapq.heappush(heap, (distance(current, stop), stop))

        dist, nearest = heapq.heappop(heap)

        route.append(nearest)
        total += dist
        unvisited.remove(nearest)
        current = nearest

    total += distance(current, terminal)
    route.append(terminal)

    return route, total

terminal = ("Terminal", 0, 0)

deliveries = [
    ("Shop A", 2, 3),
    ("Shop B", 5, 1),
    ("Shop C", 1, 5),
    ("Shop D", 6, 4)
]

route, total = nearest_neighbour(terminal, deliveries)

print("Route:")
for stop in route:
    print(stop[0])

print(f"\nTotal distance: {total:.2f}")
