import csv
import matplotlib.pyplot as plt


def plot_speedup(n):

    filename = f"final_results_{n}.csv"

    processes_list = [1, 2, 4, 8]
    chunksizes = [1, 10]

    results = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            results.append(row)

    plt.figure(figsize=(8, 5))

    for chunk in chunksizes:

        speedups = []

        for p in processes_list:

            result = next(
                r for r in results
                if int(r["Processes"]) == p
                and int(r["Chunksize"]) == chunk
            )

            speedups.append(
                float(result["Sequential Speedup"])
            )

        plt.plot(
            processes_list,
            speedups,
            marker="o",
            linewidth=2,
            label=f"Chunksize = {chunk}"
        )

    # Ideal Speedup Line
    plt.plot(
        processes_list,
        processes_list,
        linestyle="--",
        marker="x",
        label="Ideal Speedup"
    )

    plt.xlabel("Number of Processes")
    plt.ylabel("Speedup")

    plt.title(f"Speedup vs Number of Processes ({n} x {n})")

    plt.xticks(processes_list)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig(f"final_speedup_{n}.png", dpi=300)

    plt.show()

    print(f"Graph saved as final_speedup_{n}.png")


if __name__ == "__main__":

    plot_speedup(400)
    plot_speedup(800)