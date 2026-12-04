
import csv
import time

from matrix import generate_matrix
from sequential import sequential_multiply
from parallel import parallel_multiply


if __name__ == "__main__":

    n = 800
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
                    raise ValueError("Sequential and Parallel results are not equal!")

            avg_parallel = sum(parallel_times) / runs

            # Sequential Speedup
            sequential_speedup = avg_sequential / avg_parallel

            results.append({
                "processes": processes,
                "chunksize": chunksize,
                "parallel_avg": avg_parallel,
                "sequential_speedup": sequential_speedup
            })

    # =================================
    # Calculate Parallel Speedup & Efficiency
    # =================================

    for chunk in chunksizes:

        # Parallel execution with one process as baseline
        baseline = next(
            result["parallel_avg"]
            for result in results
            if result["processes"] == 1
            and result["chunksize"] == chunk
        )

        for result in results:

            if result["chunksize"] == chunk:

                p = result["processes"]

                parallel_speedup = baseline / result["parallel_avg"]
                efficiency = parallel_speedup / p

                result["parallel_speedup"] = parallel_speedup
                result["efficiency"] = efficiency

    # =================================
    # Final Results
    # =================================

    print("\n========== FINAL RESULTS ==========")

    print(f"Sequential Average: {avg_sequential:.6f} seconds")

    print(
        "\nProcesses | Chunksize | Parallel Avg | "
        "Seq Speedup | Par Speedup | Efficiency"
    )

    for result in results:

        print(
            f"{result['processes']:^9} | "
            f"{result['chunksize']:^9} | "
            f"{result['parallel_avg']:^12.6f} | "
            f"{result['sequential_speedup']:^11.3f} | "
            f"{result['parallel_speedup']:^11.3f} | "
            f"{result['efficiency']:^10.3f}"
        )

    # =================================
    # Save Results to CSV
    # =================================

    with open("results_800.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Processes",
            "Chunksize",
            "Sequential Average",
            "Parallel Average",
            "Sequential Speedup",
            "Parallel Speedup",
            "Efficiency"
        ])

        for result in results:

            writer.writerow([
                result["processes"],
                result["chunksize"],
                avg_sequential,
                result["parallel_avg"],
                result["sequential_speedup"],
                result["parallel_speedup"],
                result["efficiency"]
            ])

    print("\nResults saved successfully in results.csv")
