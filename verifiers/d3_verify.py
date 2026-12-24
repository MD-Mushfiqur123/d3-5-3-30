import json, sys, itertools

def lcs(a, b):
    if len(a) > len(b):
        a, b = b, a
    prev = [0] * (len(a) + 1)
    for ch in b:
        cur = [0] * (len(a) + 1)
        for i, ca in enumerate(a, 1):
            cur[i] = prev[i - 1] + 1 if ca == ch else max(prev[i], cur[i - 1])
        prev = cur
    return prev[len(a)]

def main():
    wit, n, d = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    words = json.load(open(wit))
    assert isinstance(words, list) and len(set(words)) == len(words)
    assert all(isinstance(x, str) and len(x) <= n and all(c in '012' for c in x) for x in words)
    conf = sum(1 for a, b in itertools.combinations(words, 2) if len(a) + len(b) - 2 * lcs(a, b) < d)
    print(f"{'VALID' if conf == 0 else 'INVALID'} size={len(words)} conflicts={conf}")
    sys.exit(0 if conf == 0 else 1)

if __name__ == '__main__':
    main()
