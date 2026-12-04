
import time

from matrix import generate_matrix
from sequential import sequential_multiply
from parallel import parallel_multiply


if __name__ == "__main__":

    n = 400
    runs = 3

    # Generate matrices only once
    A = generate_matrix(n, seed=42)
    B = generate_matrix(n, seed=100)

    # Store execution times
    sequential_times = []
    parallel_times = []

    # Run experiments 3 times
    for run in range(runs):

        print(f"\nRun {run + 1}")

        # Sequential Execution
        start = time.perf_counter()
        C_seq = sequential_multiply(A, B)
        sequential_time = time.perf_counter() - start

        sequential_times.append(sequential_time)

        # Parallel Execution
        start = time.perf_counter()
        C_par = parallel_multiply(
            A, B,
            processes=2,
            chunksize=1
        )
        parallel_time = time.perf_counter() - start

        parallel_times.append(parallel_time)

        # Check correctness
        print("Results are equal:", C_seq == C_par)

        print(f"Sequential Time: {sequential_time:.6f} seconds")
        print(f"Parallel Time: {parallel_time:.6f} seconds")

    # Calculate averages
    avg_sequential = sum(sequential_times) / runs
    avg_parallel = sum(parallel_times) / runs

    print("\n========== AVERAGE RESULTS ==========")
    print(f"Average Sequential Time: {avg_sequential:.6f} seconds")
    print(f"Average Parallel Time: {avg_parallel:.6f} seconds")
