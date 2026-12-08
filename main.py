#!/usr/bin/env python3
"""0/1 knapsack blitz solver.

Reads one batch file from /input/<id>.in, writes one answer per case to
/output/<id>.out.  Pure standard library, deterministic, single-threaded.

Per case the solver picks the cheapest exact method for the bound the
case meets (see the competition rules):
  * every usable item fits  -> their total value;
  * n <= 30                 -> meet in the middle;
  * n * W small             -> DP over capacities;
  * n * total value small   -> DP over values (min weight per value).
Both DPs use a plain in-place reverse loop: no list is built per item,
so the inner loop is just one array read, one add and one compare.
"""

import os
from bisect import bisect_right

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def dp_capacity(items, cap):
    """Best value with total weight at most cap.

    dp[x] is the best value of a set weighing at most x, so dp stays
    non-decreasing and dp[x - w] + v is always a legal move.  The
    reverse loop keeps each item used at most once.
    """
    dp = [0] * (cap + 1)
    for w, v in items:
        d = dp
        for x in range(cap, w - 1, -1):
            nv = d[x - w] + v
            if nv > d[x]:
                d[x] = nv
    return dp[cap]


def dp_value(items, cap, total_value):
    """Best value whose cheapest achieving weight is at most cap.

    dp[v] is the minimum weight of a set worth exactly v (INF when no
    such set exists); the answer is the largest v with dp[v] <= cap.
    `reach` is the total value of the items processed so far, so the
    loop only visits values that can actually be reached.
    """
    inf = cap + 1
    dp = [inf] * (total_value + 1)
    dp[0] = 0
    reach = 0
    for w, v in items:
        d = dp
        top = reach + v
        if top > total_value:
            top = total_value
        for x in range(top, v - 1, -1):
            nv = d[x - v] + w
            if nv < d[x]:
                d[x] = nv
        reach = top
    for v in range(total_value, -1, -1):
        if dp[v] <= cap:
            return v
    return 0


def _subsets(part, cap):
    sums = [(0, 0)]
    for w, v in part:
        sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= cap]
    return sums


def meet_in_middle(items, cap):
    """Exact solver for small n: split, enumerate, sort, bisect."""
    half = len(items) // 2
    left = _subsets(items[:half], cap)
    right = _subsets(items[half:], cap)
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in left:
        i = bisect_right(rw, cap - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def frontier(items, cap):
    """Pareto-frontier solver: fallback for cases no DP bounds.

    Keeps the list of (weight, value) pairs no other pair beats,
    sorted by weight with strictly increasing values.
    """
    pairs = [(0, 0)]
    for w, v in items:
        cand = [(pw + w, pv + v) for pw, pv in pairs if pw + w <= cap]
        merged = []
        i = j = 0
        npairs = len(pairs)
        ncand = len(cand)
        while i < npairs and j < ncand:
            pw, pv = pairs[i]
            cw, cv = cand[j]
            if pw < cw:
                merged.append((pw, pv))
                i += 1
            elif cw < pw:
                merged.append((cw, cv))
                j += 1
            else:
                merged.append((pw, pv if pv >= cv else cv))
                i += 1
                j += 1
        if i < npairs:
            merged.extend(pairs[i:])
        if j < ncand:
            merged.extend(cand[j:])
        pruned = []
        best = -1
        for pw, pv in merged:
            if pv > best:
                best = pv
                pruned.append((pw, pv))
        pairs = pruned
    return pairs[-1][1] if pairs else 0


def solve_case(items, cap):
    """items: list of (weight, value) with 1 <= weight <= cap, value > 0."""
    n = len(items)
    if n == 0 or cap == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= cap:
        return total_v
    if n <= 30:
        # Meet in the middle costs about 2**(n/2); a DP is cheaper
        # only when its cell count is tiny.
        if n * (cap if cap < total_v else total_v) > 50000:
            return meet_in_middle(items, cap)
    work_cap = n * (cap + 1)
    work_val = n * (total_v + 1)
    if work_cap <= work_val:
        if work_cap <= 3000000:
            return dp_capacity(items, cap)
    elif work_val <= 3000000:
        return dp_value(items, cap, total_v)
    return frontier(items, cap)


def solve_all(numbers):
    """Parse the flat integer stream; return the list of answers."""
    pos = 0
    t = numbers[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n = numbers[pos]
        cap = numbers[pos + 1]
        pos += 2
        free_value = 0
        items = []
        for _ in range(n):
            w = numbers[pos]
            v = numbers[pos + 1]
            pos += 2
            if v <= 0 or w > cap:
                continue
            if w == 0:
                free_value += v
            else:
                items.append((w, v))
        answers.append(free_value + solve_case(items, cap))
    return answers


def main():
    names = sorted(fn for fn in os.listdir(INPUT_DIR) if fn.endswith(".in"))
    name = names[0]
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()
    numbers = list(map(int, data.split()))
    answers = solve_all(numbers)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write("\n".join(str(a) for a in answers))
        f.write("\n")


if __name__ == "__main__":
    main()
