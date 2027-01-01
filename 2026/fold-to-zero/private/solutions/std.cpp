// 独立构造：依次选择 2^29, ..., 1，必要时再选择 1。数组采用 1-based 下标。
#include <bits/stdc++.h>
using namespace std;
#define V vector
typedef long long ll;

void solve() {
    int n; cin >> n;
    V < int > a(n + 1);
    for (int i = 1; i <= n; ++ i) cin >> a[i];
    for (int i = 2; i <= n; ++ i) {
        if ((a[i] & 1) != (a[1] & 1)) {
            cout << -1 << '\n';
            return;
        }
    }
    V < int > ans;
    for (int i = 29; i >= 0; -- i) ans.push_back(1 << i);
    if (! (a[1] & 1)) ans.push_back(1);
    cout << ans.size() << '\n';
    for (int x : ans) cout << x << ' ';
    cout << '\n';
}

int main() {
    ios::sync_with_stdio(0); cin.tie(0);
    int t; cin >> t;
    while (t --) solve();
    return 0;
}
