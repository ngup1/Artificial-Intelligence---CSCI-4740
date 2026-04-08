from localsearch import LocalSearchPlayground

# Example 1: PUBLIC FACILITIES PROBLEM - We decude where to place public facilities to minimize the distance from fixed spots (like homes)
print("Problem 1: Where to put public facilities")
spots_facilities = [(0, 2), (1, 8), (3, 0), (4, 3), (2, 5), (1, 1), (4, 7)]
playground_facilites = LocalSearchPlayground(height=5, width=9, spots=spots_facilities, solutions=2, mode="facilities")

print("Hill Climbing\n")
hc_facilities = playground_facilites.hill_climbing(verbose=True)

print("Hill Climbing Random Restart\n")
hcrr_facilities = playground_facilites.hill_climbing_random_restart(max_iterations=15, verbose=True)

print("Simulated Annealing\n")
sa_facilities = playground_facilites.simulated_annealing(max_iterations=80, verbose=True)

print("\nFinal comparison:")
playground_facilites.show("HC:", hc_facilities)
playground_facilites.show("HC Random Restart:", hcrr_facilities)
playground_facilites.show("Simulated Annealing:", sa_facilities)

# Example 2: SPRINKLER PROBLEM - We decide where to place sprinklers to maximize the coverage of critical plants (fixed spots) within a certain radius
print("Problem 2: Where to put sprinklers to cover plants")
spots_sprinklers = [(0, 2), (0, 7), (1, 4), (2, 0), (2, 9), (3, 3), (3, 6), (4, 1), (4, 8), (4, 4)]

playground_sprinklers = LocalSearchPlayground(
    height=6, width=11, spots=spots_sprinklers, solutions=3, mode="sprinklers", radius=2)

print("Hill Climbing\n")
hc_sprinklers = playground_sprinklers.hill_climbing(verbose=True)

print("Hill Climbing Random Restart\n")
hcrr_sprinklers = playground_sprinklers.hill_climbing_random_restart(max_iterations=15, verbose=True)

print("Simulated Annealing\n")
sa_sprinklers = playground_sprinklers.simulated_annealing(max_iterations=80, verbose=True)

print("\nFinal comparison:")
playground_sprinklers.show("HC:", hc_sprinklers)
playground_sprinklers.show("HC Random Restart:", hcrr_sprinklers)
playground_sprinklers.show("Simulated Annealing:", sa_sprinklers)
