"""Exact vertex cover via maximum clique in the complement."""
import os


def cover(n, adj):
    full = (1 << n) - 1
    comp = [full ^ (row | (1 << i)) for i, row in enumerate(adj)]
    best = 0

    def expand(pool, size):
        nonlocal best
        if size > best:
            best = size
        if size + pool.bit_count() <= best:
            return

        # Each color class is independent. A clique in any prefix
        # uses at most one vertex per color seen in that prefix.
        order = []
        colors = []
        left = pool
        color = 0
        while left:
            color += 1
            available = left
            while available:
                bit = available & -available
                v = bit.bit_length() - 1
                left ^= bit
                available &= left & ~comp[v]
                order.append(v)
                colors.append(color)

        for i in range(len(order) - 1, -1, -1):
            if size + colors[i] <= best:
                return
            v = order[i]
            expand(pool & comp[v], size + 1)
            pool ^= 1 << v

    expand(full, 0)
    return n - best


def solve(data):
    numbers = iter(map(int, data.split()))
    answers = []
    for _ in range(next(numbers)):
        n, m = next(numbers), next(numbers)
        adj = [0] * n
        for _ in range(m):
            u, v = next(numbers), next(numbers)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        answers.append(str(cover(n, adj)))
    return '\n'.join(answers) + '\n'


if __name__ == '__main__':
    name, = os.listdir('/input')
    with open('/input/' + name, 'rb') as src:
        result = solve(src.read())
    with open('/output/' + name[:-3] + '.out', 'w') as dst:
        dst.write(result)
