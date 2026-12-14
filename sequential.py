def sequential_multiply(A, B):
    n = len(A)
    C = []

    for row in A:
        result = []

        for j in range(n):
            total = 0

            for k in range(n):
                total += row[k] * B[k][j]

            result.append(total)

        C.append(result)

    return C