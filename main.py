
import csv
import time

from matrix import generate_matrix
from sequential import sequential_multiply
from parallel import parallel_multiply



if __name__ == "__main__":

    runs = 3

    processes_list = [1, 2, 4, 8]
    chunksizes = [1, 10]

    for n in [400, 800]:

        print(f"\n========== Running for N = {n} ==========")

        # Generate matrices only once
        A = generate_matrix(n, seed=42)
        B = generate_matrix(n, seed=100)

        # Sequential Execution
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

        # Parallel Execution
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

                    # Verify Sequential and Parallel results
                    max_error = max(
                        abs(C_seq[i][j] - C_par[i][j])
                        for i in range(n)
                        for j in range(n)
                    )

                    if max_error >= 1e-6:
                        raise ValueError(
                            "Sequential and Parallel results are not equal!"
                        )

                    print(
                        f"Processes: {processes}, "
                        f"Chunksize: {chunksize}, "
                        f"Run: {run + 1}, "
                        f"Time: {elapsed:.6f} seconds"
                    )

                avg_parallel = sum(parallel_times) / runs

                results.append({
                    "processes": processes,
                    "chunksize": chunksize,
                    "parallel_avg": avg_parallel
                })

        # Calculate Speedup and Efficiency using instructor's formulas
        for result in results:

            p = result["processes"]

            sequential_speedup = avg_sequential / result["parallel_avg"]

            efficiency = sequential_speedup / p

            result["sequential_speedup"] = sequential_speedup
            result["efficiency"] = efficiency

        # Print Final Results
        print("\n========== FINAL RESULTS ==========")

        print(f"Sequential Average: {avg_sequential:.6f} seconds")

        print(
            "\nProcesses | Chunksize | Parallel Avg | "
            "Speedup | Efficiency"
        )

        for result in results:

            print(
                f"{result['processes']:^9} | "
                f"{result['chunksize']:^9} | "
                f"{result['parallel_avg']:^12.6f} | "
                f"{result['sequential_speedup']:^7.3f} | "
                f"{result['efficiency']:^10.3f}"
            )

        # Save Results to CSV
        filename = f"final_results_{n}.csv"

        with open(filename, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Processes",
                "Chunksize",
                "Sequential Average",
                "Parallel Average",
                "Sequential Speedup",
                "Efficiency"
            ])

            for result in results:

                writer.writerow([
                    result["processes"],
                    result["chunksize"],
                    avg_sequential,
                    result["parallel_avg"],
                    result["sequential_speedup"],
                    result["efficiency"]
                ])

        print(f"\nResults saved successfully in {filename}")
       
