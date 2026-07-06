import math
import heapq

# Heap Functions

def push(heap, item):
    heapq.heappush(heap, item)

def pop(heap):
    return heapq.heappop(heap)

def peek(heap):
    return heap[0] if heap else None

# Distance Function

def distance(a, b):
    return math.sqrt((b[1] - a[1]) ** 2 + (b[2] - a[2]) ** 2)

# Input Validation Functions

def get_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a whole number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

# Nearest Neighbour Algorithm

def nearest_neighbour(terminal, deliveries):
    route = [terminal]
    current = terminal
    unvisited = deliveries[:]
    total = 0

    while unvisited:
        heap = []

        for stop in unvisited:
            push(heap, (distance(current, stop), stop))

        nearest = peek(heap)
        print(f"\nNearest delivery: {nearest[1][0]} ({nearest[0]:.2f} km away)")

        dist, next_stop = pop(heap)

        route.append(next_stop)
        total += dist
        unvisited.remove(next_stop)
        current = next_stop

    total += distance(current, terminal)
    route.append(terminal)

    return route, total

# Main Program

print("      DELIVERY ROUTE PLANNER")

print("\nTerminal location: Stockholm (0 km, 0 km)")

terminal = ("Stockholm", 0, 0)

deliveries = []

# Uses error handling
num_deliveries = get_int("\nHow many delivery locations are there today? ")

for i in range(num_deliveries):
    print(f"\nDelivery Location {i + 1}")

    name = input("Business name: ")

    # Uses error handling
    x = get_float("X coordinate (km): ")
    y = get_float("Y coordinate (km): ")

    deliveries.append((name, x, y))

# Calculate Route

route, total = nearest_neighbour(terminal, deliveries)

# Display Results

print("\nOPTIMISED DELIVERY ROUTE")

for i, stop in enumerate(route, start=1):
    print(f"{i}. {stop[0]}")

print(f"\nEstimated total journey: {total:.2f} km")
print("\nRoute successfully generated!")