from multiprocessing import Pool

B_global = None

def initialize_worker(B):
    global B_global
    B_global = B


def multiply_row(row):
    n = len(row)
    result = []

    for j in range(n):
        total = 0

        for k in range(n):
            total += row[k] * B_global[k][j]

        result.append(total)

    return result


def parallel_multiply(A, B, processes, chunksize):
    with Pool(
        processes=processes,
        initializer=initialize_worker,
        initargs=(B,)
    ) as pool:

        C = pool.map(multiply_row, A, chunksize=chunksize)

    return C