import sys
from test import *
import random
import numpy as np
import math

# Usage: python "localsearch test.py" 2 1

"""

 The local search playground is a grid with size height x width. When the playground is created, a set of fixed spots defined by their coordinates (x, y) are placed in the grid
 these fixed spots represent real-world objects such as houses, schools, hospitals, pharmacies, police stations, etc.

 For example, the grid below has 5 rows, 9 columns, and four fixed spots (S) at locations {(0,2), (1,8), (3,0), (4, 3)}. Stars represent the grid locations that minimize
 the total distance to the fixed spots. In this example, the minimum total cost from stars to the fixed spots is 6.

  __S______
  __*____*S
  _________
  S*_______
  ___S_____

 Local search algorithms allow to find the optimal coordinates in the grid for a given number of locations, the coordinates (x, y) minimize or maximize the total distance
 from these locations to the fixed spots

 The local search playground may be used to solve local search problems such as finding the minimum distance from a set of public services (e.g. pharmacies, hospitals, etc.) to
 some fixed spots (e.g. houses, schools, etc.) in a neighborhood represented as a grid

 The class LocalSearchPlayground provides the following functions:

 - __available_positions(self) return all available cells in the grid
 - __calculate_cost(self, current_state) calculate the sum of distances from fixed spots to the current state
 - __find_neighbors(self, row, col) return available neighbors for coordinates (row, col)
 - __is_a_fixed_spot(self, row, col) return true if coordinates (row, col) are a spot and false otherwise
 - __random_state(self) return a random state
 - __temperature(self, i) the temperature function used by simulated annealing is a decreasing function T(t) = 1/t
 - hill_climbing(self, max_iterations=25, verbose=True)
 - hill_climbing_random_restart(self, max_iterations=20, verbose=True)
 - simulated_annealing(self, max_iterations=100, verbose=True)
 - show(self, title, solutions=[]) prints out the grid and the solution

 The class LocalSearchPlayground implements three local search algorithms: hill climbing, hill climbing with random restart, and simulated annealing

 - Hill climbing is a simple greedy algorithm that stops when it finds a local maximum by choosing what looks best locally
   The value of the current state is compared with its neighbor states. If any neighbor is better, the current state takes the value of the best neighbor
 - Hill climbing with random restart runs hill climbing multiple times and returns the best solution
 - Simulated annealing is a probabilistic method that approximates the global optimum for an optimization problem in a large search space

"""

class LocalSearchPlayground():
    def __init__(self, height, width, spots, solutions, mode="facilities", radius = 3):
        self.__height = height
        self.__width = width
        self.__solutions = solutions
        self.__infinity = float('inf')
        self.__mode = mode 
        self.__radius = radius

        # initialize the coordinates of the fixed spots with pairs (x, y) of the input list spots

        self.__spots = set()

        for spot in spots:
            self.__spots.add((spot[0], spot[1]))

    def __available_positions(self):
        # return all available cells in the grid

        positions = set()

        for row in range(self.__height):
            for col in range(self.__width):
                positions.add((row, col))

        # remove positions occupied by the fixed spots

        for spot in self.__spots:
            positions.remove(spot)

        return positions
    
    def __calculate_sprinkler_cost(self, current_state):
        # Problem 2 sprinkler placement

        num_sprinklers = len(current_state)

        # Count how many spots are covered by at least one sprinkler
        covered_spots = 0
        for spot in self.__spots:
            r_spot, c_spot = spot
            covered = False
            for sprinkler in current_state:
                r_s, c_s = sprinkler
                # Manhattan distance coverage with radius 
                if abs(r_spot - r_s) + abs(c_spot - c_s) <= self.__radius:
                    covered = True
                    break
            if covered:
                covered_spots += 1

        num_spots = len(self.__spots)
        uncovered_spots = num_spots - covered_spots

        # Weight
        alpha = 10  # penalty per uncovered spot
        beta = 1      # penalty per sprinkler

        cost = alpha * uncovered_spots + beta * num_sprinklers
        return cost


    def __calculate_cost(self, current_state):
        if self.__mode == "facilities":
        
        # calculate the sum of distances from fixed spots to the current state

            cost = 0
            for spot in self.__spots:
                min_distance = min(
                    abs(spot[0] - facility[0]) + abs(spot[1] - facility[1])
                    for facility in current_state
                )
                cost += min_distance
            return cost
        
        elif self.__mode =="sprinklers":
            return self.__calculate_sprinkler_cost(current_state)
        

        for spot in self.__spots:
            cost += min(
                abs(spot[0] - current[0]) + abs(spot[1] - current[1])
                for current in current_state
            )

        return cost

    def __find_neighbors(self, row, col):
        available_neighbors = []

        # calculate coordinates for neighbors

        neighbors = [ (row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1) ]

        # check if coordinates (r, c) are valid and it is an available neighbor

        for r, c in neighbors:
            if r >= 0 and r < self.__height and c >= 0 and c < self.__width and not (r, c) in self.__spots and not (r, c) in self.__current_state:
                available_neighbors.append((r, c))

        return available_neighbors

    def __is_a_fixed_spot(self, row, col):
        # return true if coordinates (row, col) are a spot and false otherwise

        return (row, col) in self.__spots

    def __random_state(self):
        # return a random state

        random_state = set()

        for i in range(self.__solutions):
            random_state.add(random.choice(list(self.__available_positions())))

        return random_state

    def hill_climbing(self, verbose=True):
        # set a random current state

        self.__current_state = self.__random_state()

        # show initial random state

        if verbose:
            self.show("Initial random state", self.__current_state)

        i = 0

        while True:
            if verbose:
                print(str(i) + ":", "Cost of the current state is", self.__calculate_cost(self.__current_state), "with solutions", self.__current_state)
                i+=1

            best_neighbors = []
            best_neighbor_cost = self.__infinity

            # explore the neighbors of the current state, the solutions are represented with the character '*' and may have up to 4 neighbors

            for solution in self.__current_state:
                # *solution unpacks the row and the column of the location

                solution_neighbors = self.__find_neighbors(*solution)

                # calculate the cost of the neighbors

                for current_neighbor in solution_neighbors:
                    # copy the current state and replace the location of the current solution by a neighbor in solution_neighbors

                    neighbor = self.__current_state.copy()
                    neighbor.remove(solution)
                    neighbor.add(current_neighbor)

                    # calculate the cost of the neighbor

                    cost = self.__calculate_cost(neighbor)

                    # the list of best neighbors contains one or more neighbors with the best cost

                    if cost < best_neighbor_cost:
                        best_neighbor_cost = cost
                        best_neighbors = [neighbor]
                    elif cost == best_neighbor_cost:
                        best_neighbors.append(neighbor)

            # the search terminates when the cost of the best neighbor is not better than the cost of the current state
            # stochastic hill climbing chooses randomly from higher-valued neighbors to go to any direction that improves the current state

            if best_neighbor_cost >= self.__calculate_cost(self.__current_state):
                return self.__current_state
            else:
                self.__current_state = random.choice(best_neighbors)

            

    def hill_climbing_random_restart(self, max_iterations=25, verbose=True):

        # code for hill climbing with random restart
        best_cost = self.__infinity
        for i in range(max_iterations):
            current_state = self.hill_climbing(verbose=False)
            current_cost = self.__calculate_cost(current_state)

            if verbose:
                print(str(i) + ":", "Cost of curr state is", current_cost, "with solulus", current_state, end ="")
                print(", best cost so far is", best_cost, end ="")

            if current_cost < best_cost:
                best_cost = current_cost
                best_state = current_state

            if verbose:
                print(",best cost is now", best_cost)

        return best_state
    
    @staticmethod
    def __temperature(t_max, t_min, n):
        alpha = (t_min / t_max) ** (1 / (n - 1))

        return t_max * alpha ** np.arange(n)

    def simulated_annealing(self, max_iterations=100, threshold=0.7, verbose=True):
        # the temperature follows an exponential decay, decreasing at a rate proportional to its current value

        temp = self.__temperature(1000, 10, max_iterations)

        # set a random current state

        self.__current_state = self.__random_state()

        best_state = self.__current_state
        best_cost = self.__calculate_cost(self.__current_state)

        # show initial random state

        if verbose:
            self.show("Initial random state", self.__current_state)

        for i in range(max_iterations):
            if verbose:
                print(str(i) + ":", "Cost of the current state is", self.__calculate_cost(self.__current_state), "with solutions", self.__current_state, end="")

            best_neighbors = []
            best_neighbor_cost = self.__infinity

            # explore the neighbors of the current state, the solutions are represented with the character '*' and may have up to 4 neighbors

            for solution in self.__current_state:
                # *solution unpacks the row and the column of the location

                solution_neighbors = self.__find_neighbors(*solution)

                # calculate the cost of the neighbors

                for current_neighbor in solution_neighbors:
                    # copy the current state and replace the location of the current solution by a neighbor in solution_neighbors

                    neighbor = self.__current_state.copy()
                    neighbor.remove(solution)
                    neighbor.add(current_neighbor)

                    # calculate the cost of the neighbor

                    cost = self.__calculate_cost(neighbor)

                    # the list of best neighbors contains one or more neighbors with the best cost

                    if cost < best_neighbor_cost:
                        best_neighbor_cost = cost
                        best_neighbors = [neighbor]
                    elif cost == best_neighbor_cost:
                        best_neighbors.append(neighbor)

            # choose a random neighbor and compare its cost with the cost of the current state

            random_neighbor = random.choice(best_neighbors)

            # delta = cost of the current state - cost of the random neighbor

            delta = self.__calculate_cost(self.__current_state) - self.__calculate_cost(random_neighbor)

            # if delta > 0, update the current state with a better random neighbor
            # if delta < 0, update the current state with a worse random neighbor if probability exp(delta/temperature(i)) >= threshold

            if verbose:
                print(", cost of the random neighbor is",self.__calculate_cost(random_neighbor))

            if delta > 0:
                self.__current_state = random_neighbor

                if verbose:
                    print(" " * len(str(i) + ":"), "Delta", delta, "is > 0, choose a better random neighbor with cost", self.__calculate_cost(self.__current_state), "and solutions", self.__current_state)

            elif delta < 0:
                if math.exp(delta/temp[i]) >= threshold:
                    self.__current_state = random_neighbor

                    if verbose:
                        print(" " * len(str(i) + ":"), "Delta", delta, "is < 0, choose a worse random neighbor with cost", self.__calculate_cost(self.__current_state), end="")
                        print(" and probability", round(np.exp(delta/temp[i]), 4))

            # save the best state

            if self.__calculate_cost(self.__current_state) < best_cost:
                best_cost = self.__calculate_cost(self.__current_state)
                best_state = self.__current_state

        return best_state


    def show(self, title, solutions=[]):
        print("\n" + title + "\n")

        for i in range(self.__height):
            for j in range(self.__width):
                if self.__is_a_fixed_spot(i, j):
                    print("S", end="")
                elif (i, j) in solutions:
                    print("*", end="")
                else:
                    print("_", end="")

            print(" ")

        if len(solutions) != 0:
            print("\nBest cost is", self.__calculate_cost(solutions), "with solutions", solutions, "\n")



    


    def find(data, compare):
        m = data[0]
        for value in data:
            if compare(value, m) < 0:
                m = value

        return m
    
    def minimum(a, b):
        return a - b
    
    def maximum(a, b):
        return b - a
    
    