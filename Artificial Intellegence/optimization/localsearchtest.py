from localsearch import LocalSearchPlayground
import random
import sys

'''
def helper_functions_test(self, verbose=True):
        # set a random current state

        self.__current_state = self.__random_state()

        # show initial random state

        if verbose:
            self.show("Initial random state", self.__current_state)

        # the current state has self.__solutions (e.g. public services), the number of solutions given when the playground is instantiated

        for solution in self.__current_state:
            print ("Solution", solution, "has ", end="")

            # explore the neighbors of the current state which has self.__solutions, each solution may have up to 4 neighbors

            solution_neighbors = self.__find_neighbors(*solution)

            print ("neighbors", solution_neighbors, "\n")

            # generate set of neighbors

            for current_neighbor in solution_neighbors:
                # copy the current state

                neighbor = self.__current_state.copy()

                # replace the solution by current_neighbor

                neighbor.remove(solution)
                neighbor.add(current_neighbor)

                # the cost of the neighbor

                print ("  Neighbor", current_neighbor, "cost is", self.__calculate_cost(neighbor))

            print ("")
'''

if __name__=="__main__":

    if len(sys.argv) == 3:
        total_solutions = int(sys.argv[1])
        show_trace = False if int(sys.argv[2]) == 0 else True
    else:
        total_solutions = 2
        show_trace = True

    #
    # 5x9 grid with 4 fixed spots and max_solutions with minimum cost
    #

    search = LocalSearchPlayground(height=5, width=9, spots=[(0,2), (1,8), (3,0), (4, 3)], solutions=total_solutions)

    #print ("\nHill Climbing Search:\n")
    #solution = search.hill_climbing(verbose=show_trace)
    #search.show("Final state", solution)
    #search.hill_climbing_random_restart(max_iterations=20, verbose=show_trace)


    print("\nSimulated Annealing Search:\n")

    solution = search.simulated_annealing(max_iterations=100, threshold=0.7, verbose=show_trace)
    search.show("Final state", solution) 

