import os, sys
sys.setrecursionlimit(10000)

def solve_one(n, adj):
    # adj: list of neighbor bitmasks (no self loops)
    # returns minimum vertex cover size via branch and bound
    best = [n + 1]
    memo = {}

    def greedy_ub(mask):
        # maximal matching endpoints + greedy degree cover, take min
        m = mask
        cnt = 0
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            nb = adj[v] & m
            if nb:
                u = (nb & -nb).bit_length() - 1
                cnt += 2
                m &= ~((1 << v) | (1 << u))
            else:
                m &= ~lsb
        return cnt

    def matching_lb(mask):
        # size of a maximal matching = lower bound
        m = mask
        cnt = 0
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            nb = adj[v] & m
            if nb:
                u = (nb & -nb).bit_length() - 1
                cnt += 1
                m &= ~((1 << v) | (1 << u) | adj[v] | adj[u])
            else:
                m &= ~lsb
        return cnt

    def rec(mask, taken):
        # reductions: isolated vertices drop; degree-1: take neighbor
        while True:
            if not mask:
                if taken < best[0]:
                    best[0] = taken
                return
            # find isolated / degree1
            m = mask
            changed = False
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                nb = adj[v] & mask
                if not nb:
                    mask &= ~lsb
                    changed = True
                elif nb & (nb - 1) == 0:
                    # degree 1: neighbor in cover
                    taken += 1
                    mask &= ~(lsb | nb)
                    changed = True
                    break
                m &= ~lsb
            if not changed:
                break
        if taken >= best[0]:
            return
        got = memo.get(mask)
        if got is not None and got <= taken:
            return
        memo[mask] = taken
        lb = matching_lb(mask)
        if taken + lb >= best[0]:
            return
        # pick max degree vertex
        m = mask
        bv = -1
        bd = -1
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            d = (adj[v] & mask).bit_count()
            if d > bd:
                bd = d
                bv = v
            m &= ~lsb
        nb = adj[bv] & mask
        # branch: take bv
        rec(mask & ~(1 << bv), taken + 1)
        # branch: take all neighbors of bv
        rec(mask & ~nb & ~(1 << bv), taken + bd)

    full = (1 << n) - 1
    # initial upper bound from greedy matching cover
    best[0] = greedy_ub(full)
    rec(full, 0)
    return best[0]

def main():
    inp = None
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    if names:
        inp = '/input/' + names[0]
        data = open(inp, 'rb').read().split()
    else:
        data = sys.stdin.buffer.read().split()
    nums = list(map(int, data))
    if not nums:
        return
    t = nums[0]
    i = 1
    out = []
    for _ in range(t):
        n = nums[i]; m = nums[i + 1]; i += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[i]; v = nums[i + 1]; i += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        out.append(str(solve_one(n, adj)))
    text = '\n'.join(out) + '\n'
    if inp:
        base = os.path.basename(inp)
        if base.endswith('.in'):
            base = base[:-3] + '.out'
        else:
            base = base + '.out'
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/' + base, 'w') as f:
                f.write(text)
            return
        except OSError:
            pass
    sys.stdout.write(text)

if __name__ == '__main__':
    main()
