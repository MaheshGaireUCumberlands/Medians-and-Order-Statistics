# Part1/empirical_analysis.py
import time
import random
import matplotlib.pyplot as plt
from deterministic_selection import median_of_medians
from randomized_selection import randomized_select
import os

# Function to generate arrays
def generate_array(size, order="random"):
    if order == "random":
        return [random.randint(1, size*10) for _ in range(size)]
    elif order == "sorted":
        return list(range(1, size+1))
    elif order == "reverse":
        return list(range(size, 0, -1))

# Test configurations
sizes = [100, 1000, 5000, 10000]
distributions = ["random", "sorted", "reverse"]

# Store results
results_deterministic = {dist: [] for dist in distributions}
results_randomized = {dist: [] for dist in distributions}

# Run experiments
for dist in distributions:
    for size in sizes:
        arr = generate_array(size, order=dist)
        k = size // 2  # median

        # Deterministic
        arr_copy = arr.copy()
        start = time.time()
        median_of_medians(arr_copy, k)
        end = time.time()
        results_deterministic[dist].append(end - start)

        # Randomized
        arr_copy = arr.copy()
        start = time.time()
        randomized_select(arr_copy, k)
        end = time.time()
        results_randomized[dist].append(end - start)

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
plots_dir = os.path.join(script_dir, "plots")

# Make sure the plots folder exists
if not os.path.exists(plots_dir):
    os.makedirs(plots_dir)


# Plot results
plt.figure(figsize=(10, 6))
for dist in distributions:
    plt.plot(sizes, results_deterministic[dist], marker='o', label=f'Deterministic - {dist}')
    plt.plot(sizes, results_randomized[dist], marker='x', linestyle='--', label=f'Randomized - {dist}')

plt.xlabel("Array Size")
plt.ylabel("Time (seconds)")
plt.title("Deterministic vs Randomized Selection Performance")
plt.legend()
plt.grid(True)
plt.savefig(os.path.join(plots_dir, "selection_performance.png"))
plt.show()
