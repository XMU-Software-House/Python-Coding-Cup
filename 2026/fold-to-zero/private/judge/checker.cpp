// testlib 校验器；不比较参考答案，独立判断无解声明并模拟操作。
#include "testlib.h"
#include <bits/stdc++.h>
using namespace std;
#define V vector
typedef long long ll;

int main(int argc, char *argv[]) {
    registerTestlibCmd(argc, argv);
    int t = inf.readInt(1, 10000);
    for (int tc = 1; tc <= t; ++ tc) {
        int n = inf.readInt(1, 200000);
        V < ll > a(n + 1);
        bool mixed = 0;
        for (int i = 1; i <= n; ++ i) {
            a[i] = inf.readLong(0LL, 1000000000LL);
            if ((a[i] & 1) != (a[1] & 1)) mixed = 1;
        }
        int k = ouf.readInt(-1, 40, "k");
        if (k == -1) {
            if (! mixed) quitf(_wa, "Case %d has a solution", tc);
            continue;
        }
        for (int j = 0; j < k; ++ j) {
            ll x = ouf.readLong(0LL, 1000000000LL, "x");
            for (int i = 1; i <= n; ++ i) a[i] = abs(a[i] - x);
        }
        for (int i = 1; i <= n; ++ i) {
            if (a[i]) quitf(_wa, "Case %d: element %d is not zero", tc, i);
        }
    }
    if (! ouf.seekEof()) quitf(_wa, "Extra output");
    quitf(_ok, "All %d cases are valid", t);
}
