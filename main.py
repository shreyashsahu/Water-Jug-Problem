
from collections import deque

def water_jug_bfs(capacity_a, capacity_b, target):

    start = (0, 0)

    queue = deque([(start, [start])])
    visited = {start}

    while queue:

        (a, b), path = queue.popleft()

        if a == target or b == target:
            print("\nSolution Found!")
            print("Steps:", len(path) - 1)

            for step, state in enumerate(path):
                print(f"Step {step}: Jug A = {state[0]}L, Jug B = {state[1]}L")

            return

        possible_states = [
            (capacity_a, b),
            (a, capacity_b),
            (0, b),
            (a, 0),
            (a - min(a, capacity_b - b), b + min(a, capacity_b - b)),
            (a + min(b, capacity_a - a), b - min(b, capacity_a - a))
        ]

        for new_state in possible_states:

            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [new_state]))

    print("No solution possible!")


print("WATER JUG PROBLEM")
print("-----------------")

jug_a = int(input("Enter capacity of Jug A: "))
jug_b = int(input("Enter capacity of Jug B: "))
target = int(input("Enter target quantity: "))

if target < 0 or target > max(jug_a, jug_b):
    print("Invalid target quantity!")

elif jug_a <= 0 or jug_b <= 0:
    print("Jug capacities must be positive!")

else:
    water_jug_bfs(jug_a, jug_b, target)
