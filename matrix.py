import random

def generate_matrix(n, seed):
    rng = random.Random(seed)

    return [
        [rng.randint(1, 10) for _ in range(n)]
        for _ in range(n)
    ]