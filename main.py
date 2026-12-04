import csv
import time

from matrix import generate_matrix
from sequential import sequential_multiply
from parallel import parallel_multiply


if __name__ == "__main__":

    n = 400
    runs = 3

    processes_list = [1, 2, 4, 8]
    chunksizes = [1, 10]

    # Generate matrices only once
    A = generate_matrix(n, seed=42)
    B = generate_matrix(n, seed=100)

    # =================================
    # Sequential Execution
    # =================================

    sequential_times = []

    print("Running Sequential Multiplication...")

    for run in range(runs):

        start = time.perf_counter()
        C_seq = sequential_multiply(A, B)
        elapsed = time.perf_counter() - start

        sequential_times.append(elapsed)

        print(f"Sequential Run {run + 1}: {elapsed:.6f} seconds")

    avg_sequential = sum(sequential_times) / runs

    print(f"\nAverage Sequential Time: {avg_sequential:.6f} seconds")

    # =================================
    # Parallel Execution
    # =================================

    print("\nRunning Parallel Experiments...")

    results = []

    for chunksize in chunksizes:

        for processes in processes_list:

            parallel_times = []

            for run in range(runs):

                start = time.perf_counter()

                C_par = parallel_multiply(
                    A,
                    B,
                    processes=processes,
                    chunksize=chunksize
                )

                elapsed = time.perf_counter() - start
                parallel_times.append(elapsed)

                print(
                    f"Processes: {processes}, "
                    f"Chunksize: {chunksize}, "
                    f"Run: {run + 1}, "
                    f"Time: {elapsed:.6f} seconds"
                )

                # Check correctness
                if C_seq != C_par:
                    print("ERROR: Results are not equal!")
                    break

            else:
                avg_parallel = sum(parallel_times) / runs

                # Calculate speedup and efficiency
                speedup = avg_sequential / avg_parallel
                efficiency = speedup / processes

                results.append((
                    processes,
                    chunksize,
                    avg_parallel,
                    speedup,
                    efficiency
                ))

    # =================================
    # Final Results
    # =================================

    print("\n========== FINAL RESULTS ==========")

    print(f"Sequential Average: {avg_sequential:.6f} seconds")

    print(
        "\nProcesses | Chunksize | Parallel Avg | Speedup | Efficiency"
    )

    for p, chunk, avg, speedup, efficiency in results:

        print(
            f"{p:^9} | {chunk:^9} | "
            f"{avg:^12.6f} | {speedup:^7.3f} | "
            f"{efficiency:^10.3f}"
        )
    # Save results to CSV
    with open("results.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Processes",
            "Chunksize",
            "Sequential Average",
            "Parallel Average",
            "Speedup",
            "Efficiency"
        ])

        for p, chunk, avg, speedup, efficiency in results:

            writer.writerow([
                p,
                chunk,
                avg_sequential,
                avg,
                speedup,
                efficiency
            ])

    print("\nResults saved successfully in results.csv")