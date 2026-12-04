import random

alpha = 1 # pheromone importance
beta = 2 # visibility importance
rho = 0.5 # evaporation rate
Q = 1 # pheromone deposit factor
m = 10 # number of ants
iterations = 50
tau_initial = 0.1 # initial pheromone level

G = [[0, 10, 40, 25, None],     # distance matrix
     [10, 0, 17, 15, 35],
     [40, 17, 0, None, 30],
     [25, 15, None, 0, 5],
     [None, 35, 30, 5, 0]]

n = len(G) # Number of cities

T = [[tau_initial for _ in range(n)] for _ in range(n)]   # Pheromone matrix

best_tour = None
best_tour_length = float('inf') # Initialize with infinity so that any other tour will be better


def ACO():
    global best_tour, best_tour_length
    init_pheromone()
    for iter in range(iterations):
        for _ in range(m):   # one tour per ant (was "for m in range(m)", which raised UnboundLocalError)
            tour, tour_length = build_tour(G)
            if tour_length < best_tour_length:
                best_tour = tour[:]  # Create a copy
                best_tour_length = tour_length
        pheromone_update()


def init_pheromone():
    global T    # Access the global variable
    for i in range(n):
        for j in range(n):
            if G[i][j] is not None:
                T[i][j] = tau_initial   # for every ant initializing pheromone level to tau_initial


def build_tour(G):
    start_city = random.randrange(n)
    tour_indices = [start_city]
    tour_length = 0
    current_city_index = start_city

    for _ in range(n - 1):
        j = select_next_city(current_city_index, tour_indices)
        if j == -1:  # No available cities
            tour_length = float('inf')  # Invalid tour
            return tour_indices, tour_length  # Return indices directly
        tour_indices.append(j)
        tour_length += G[current_city_index][j]
        current_city_index = j

    if G[current_city_index][start_city] is not None:
        tour_length += G[current_city_index][start_city]
    else:
        tour_length = float('inf')
    return tour_indices, tour_length  # Return indices directly


def select_next_city(i, visited):
    available_cities = [j for j in range(n) if j not in visited and G[i][j] is not None]

    if not available_cities:  # No available cities to go to
        return -1  # Or handle it as you see fit

    probabilities = []
    total_sum = 0

    for j in available_cities:
        total_sum += (T[i][j]**alpha) * ((1.0 / G[i][j])**beta)

    for j in available_cities:
        probability = ((T[i][j]**alpha) * ((1.0 / G[i][j])**beta)) / total_sum if total_sum > 0 else 0
        probabilities.append((j, probability))

    next_city = roulette_wheel(probabilities)

    if next_city == -1:  # Shouldn't happen now, but just in case
        next_city = random.choice(available_cities) if available_cities else -1
    return next_city


def roulette_wheel(probabilities):
    if not probabilities:  # Check if the list is empty
        return -1  # Indicate failure

    cumulative_probability = 0
    random_number = random.random()

    for city, probability in probabilities:
        cumulative_probability += probability
        if random_number < cumulative_probability:
            return city

    return probabilities[-1][0]  # Handle potential rounding issues


def pheromone_update():
    global T
    # Evaporation
    for i in range(n):
        for j in range(n):
            if G[i][j] is not None:
                T[i][j] = (1 - rho) * T[i][j]

    # Pheromone deposit (only on the best tour)
    if best_tour:
        for i in range(n - 1):
            city1 = best_tour[i]
            city2 = best_tour[i + 1]
            T[city1][city2] += Q / best_tour_length if best_tour_length > 0 else 0
            T[city2][city1] += Q / best_tour_length if best_tour_length > 0 else 0 #for undirected graph
        # Return to start city
        city1 = best_tour[-1]
        city2 = best_tour[0]
        T[city1][city2] += Q / best_tour_length if best_tour_length > 0 else 0
        T[city2][city1] += Q / best_tour_length if best_tour_length > 0 else 0  #for undirected graph


if __name__ == "__main__":
    ACO()

if __name__ == "__main__" and best_tour:
    best_tour_display = [city_index + 1 for city_index in best_tour]
    print("Best Tour :", best_tour_display)  # Print indices directly
    print("Best Tour Length:", best_tour_length)
else:
    print("No best tour found.")