from itertools import permutations

n = 4
with open('prog2_out.txt', 'w') as fout:
    for p in range(1, n + 1):
        for q in range(1, n + 1):
            if q != p:
                for perm in permutations(list(range(1, n + 1))):
                    if perm.index(p) < perm.index(q):
                        fout.write(' '.join(map(str, perm)))
                        fout.write('\n')