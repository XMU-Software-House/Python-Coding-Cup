import sys
import math
from array import array

nn, mm = map(int, sys.stdin.readline().split())
mx = nn * nn + nn
mt = nn * nn
ww = array('I', [0]) * ((mx + 1) * (mt + 1))

for ee in range(1, nn + 1):
    for cc in range(1, nn + 1):
        ba = cc * ee
        for dd in range(1, nn + 1):
            ss = ba + dd
            for bb in range(1, nn + 1):
                tt = bb * ee
                ii = ss * (mt + 1) + tt
                ww[ii] += 1

ca = {}
an = 0

for ss in range(1, mx + 1):
    of = ss * (mt + 1)
    for tt in range(1, mt + 1):
        wt = ww[of + tt]
        if wt:
            qq = math.gcd(ss, tt)
            pp = ss // qq
            rr = tt // qq
            if pp + rr <= mm:
                ke = pp * (mt + 1) + rr
                if ke not in ca:
                    va = 0
                    for aa in range(1, nn + 1):
                        de = aa * pp + rr
                        if de > mm:
                            break
                        va += mm // de
                    ca[ke] = va
                an += wt * ca[ke]

print(an)