import sys as sy
import bisect as bs

def mn():
    da = sy.stdin.read().split()
    nn = int(da[0])
    pp = int(da[1])
    qq = int(da[2])
    cc = int(da[3])

    fa = [1] * (nn + 1)
    for ii in range(1, nn + 1):
        fa[ii] = fa[ii - 1] * ii

    aa = [jj for jj in range(1, nn + 1) if jj != qq]
    hp = False
    an = []

    for po in range(nn):
        rr = nn - po
        if hp:
            bb = fa[rr - 1]
            kk = (cc - 1) // bb
            cc -= bb * kk
            an.append(aa[kk])
            del aa[kk]
        elif rr == 2:
            an.append(pp)
            aa = [qq]
            hp = True
        else:
            bb = fa[rr - 1] // 2
            id = aa.index(pp)
            if cc <= bb * id:
                kk = (cc - 1) // bb
                cc -= bb * kk
                an.append(aa[kk])
                del aa[kk]
            else:
                cc -= bb * id
                if cc <= bb * 2:
                    an.append(pp)
                    del aa[id]
                    hp = True
                    bs.insort(aa, qq)
                else:
                    cc -= bb * 2
                    kk = (cc - 1) // bb
                    cc -= bb * kk
                    jj = id + 1 + kk
                    an.append(aa[jj])
                    del aa[jj]

    sy.stdout.write(' '.join(map(str, an)) + '\n')

if __name__ == '__main__':
    mn()