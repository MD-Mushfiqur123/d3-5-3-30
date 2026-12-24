import json, sys, itertools

def insdel_dist(a, b):
    la, lb = len(a), len(b)
    prev = list(range(lb + 1))
    for i in range(1, la + 1):
        cur = [i] + [0] * lb
        ca = a[i - 1]
        for j in range(1, lb + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (0 if ca == b[j - 1] else 2))
        prev = cur
    return prev[lb]

if __name__ == '__main__':
    code = json.load(open(sys.argv[1]))
    d = int(sys.argv[2])
    assert isinstance(code, list) and len(set(code)) == len(code)
    worst = min(insdel_dist(a, b) for a, b in itertools.combinations(code, 2))
    print(f"size={len(code)} minDist={worst} {'VALID' if worst >= d else 'INVALID'}")
    sys.exit(0 if worst >= d else 1)
