"""Exact 0/1 knapsack solver (Python 3.13, standard library only).

Reads a batch of cases from /input/<id>.in and writes one answer line per
case to /output/<id>.out.  Every case is solved exactly; per case the
cheapest exact method is picked from the four bounds the task guarantees:

  * every usable item fits            -> sum of values
  * n * W small                        -> DP over capacities
  * n * total value small              -> DP over values (min weight)
  * n <= 30                            -> meet in the middle
  * anything else (safety net)         -> Pareto-frontier DP

Usable items are pre-filtered (weight <= W, value > 0); a zero-value item
can never raise the optimum and an overweight item can never be taken.
"""

import os
from bisect import bisect_right

INF = 1 << 62


def dp_capacity(items, W):
    """Max value with capacity W.  dp[c] = best value using weight <= c."""
    dp = [0] * (W + 1)
    lim = W + 1
    for w, v in items:
        src = dp[:lim - w]
        dp[w:] = [a if a >= b else b
                  for a, b in zip(dp[w:], [x + v for x in src])]
    return dp[W]


def dp_value(items, W, total_v):
    """Min weight to reach each value; answer is the largest value whose
    min weight fits in W."""
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    lim = total_v + 1
    for w, v in items:
        src = dp[:lim - v]
        dp[v:] = [a if a <= b else b
                  for a, b in zip(dp[v:], [x + w for x in src])]
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def _subsets(part, W):
    subs = [(0, 0)]
    for w, v in part:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= W]
    return subs


def meet_in_middle(items, W):
    """n <= 30: enumerate both halves, keep the Pareto frontier of the
    second half, binary-search the best partner for each first-half subset."""
    half = len(items) // 2
    left = _subsets(items[:half], W)
    right = _subsets(items[half:], W)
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
        j = bisect_right(rw, W - w) - 1
        if j >= 0:
            t = v + rv[j]
            if t > ans:
                ans = t
    return ans


def pareto_dp(items, W):
    """Exact fallback: keep the list of (weight, value) pairs no other pair
    beats, item by item.  Correct for any input, used only when no bound
    applies (the task guarantees that never happens)."""
    front = [(0, 0)]
    for w, v in items:
        new = [(fw + w, fv + v) for fw, fv in front if fw + w <= W]
        merged = sorted(front + new)
        pruned = []
        best = -1
        for fw, fv in merged:
            if fv > best:
                best = fv
                pruned.append((fw, fv))
        front = pruned
    return front[-1][1]


def solve_case(raw_items, W):
    """raw_items: list of (weight, value) as read.  Returns the optimum."""
    total_w = 0
    total_v = 0
    items = []
    for w, v in raw_items:
        if w <= W and v > 0:
            items.append((w, v))
            total_w += w
            total_v += v
    if not items:
        return 0
    if total_w <= W:
        return total_v

    # NOTE: pairwise "dominance" pruning (dropping an item when a lighter
    # item has at least its value) is WRONG for 0/1 knapsack: the optimum
    # may take both items, e.g. W=10, (4,40) and (6,30) -> 70, not 40.
    # So no item is dropped here beyond the usable filter above; the
    # bounds (n*W or n*total value <= 2,000,000) keep the DPs fast.
    n = len(items)

    cost_cap = n * W
    cost_val = n * total_v
    cost_mitm = (1 << (n // 2 + 1)) * 8 if n <= 30 else None

    if cost_cap <= 2000000 and (cost_mitm is None or cost_cap <= cost_mitm) \
            and cost_cap <= cost_val:
        return dp_capacity(items, W)
    if cost_val <= 2000000 and (cost_mitm is None or cost_val <= cost_mitm):
        return dp_value(items, W, total_v)
    if cost_mitm is not None:
        return meet_in_middle(items, W)
    if cost_cap <= 2000000:
        return dp_capacity(items, W)
    if cost_val <= 2000000:
        return dp_value(items, W, total_v)
    return pareto_dp(items, W)


def main():
    in_dir = "/input"
    out_dir = "/output"
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))

    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n = nums[pos]
        w_cap = nums[pos + 1]
        pos += 2
        raw = []
        for _ in range(n):
            raw.append((nums[pos], nums[pos + 1]))
            pos += 2
        answers.append(solve_case(raw, w_cap))

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, name[:-3] + ".out")
    with open(out_path, "w") as fh:
        fh.write("\n".join(map(str, answers)))
        fh.write("\n")


if __name__ == "__main__":
    main()
