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


# def parallel_multiply(A, B, processes, chunksize):
#     with Pool(
#         processes=processes,
#         initializer=initialize_worker,
#         initargs=(B,)
#     ) as pool:

#         C = pool.map(multiply_row, A, chunksize=chunksize)

#     return C
import time


def parallel_multiply(A, B, processes, chunksize):
    t0 = time.perf_counter()
    with Pool(
        processes=processes,
        initializer=initialize_worker,
        initargs=(B,)
    ) as pool:
        t1 = time.perf_counter()
        C = pool.map(multiply_row, A, chunksize=chunksize)
        t2 = time.perf_counter()
    t3 = time.perf_counter()

    print(f"  [Pool Create: {t1-t0:.3f}s | Map/Work: {t2-t1:.3f}s | Close: {t3-t2:.3f}s]")
    return C