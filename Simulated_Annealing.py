import random
import math

def objective_function(x):
    return x**2

def simulated_annealing():
    # Initial solution
    current_solution = random.uniform(-10, 10)
    current_cost = objective_function(current_solution)

    # Initial temperature and cooling rate
    temperature = 1000
    cooling_rate = 0.95
    min_temperature = 0.001

    best_solution = current_solution
    best_cost = current_cost

    while temperature > min_temperature:

        # Generate a new neighboring solution
        new_solution = current_solution + random.uniform(-1, 1)
        new_cost = objective_function(new_solution)

        # Calculate change in cost
        delta = new_cost - current_cost

        # Accept better solution or sometimes worse solution
        if delta < 0 or random.random() < math.exp(-delta / temperature):
            current_solution = new_solution
            current_cost = new_cost

        # Update best solution
        if current_cost < best_cost:
            best_solution = current_solution
            best_cost = current_cost

        # Reduce temperature
        temperature *= cooling_rate

    return best_solution, best_cost


# Main program
solution, cost = simulated_annealing()

print("Best Solution:", solution)
print("Minimum Cost:", cost)
