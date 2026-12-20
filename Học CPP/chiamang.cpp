#include <bits/stdc++.h>

#define N 1000
using namespace std;

int a[N + 3];
int n, s = 0;

int tim_vi_tri()
{
	if (s % 2 == 1) return 0;
	int t = 0;
	for (int i=1; i<=n; i++) {
		t += a[i];
		if (i == 655) clog << 2 * t;
		if (t * 2 == s) return i;
	}
	return 0;
}

int main() {
	freopen("chiamang.inp", "r", stdin);
	freopen("chiamang.out", "w", stdout);
	cin >> n;
	for (int i=1; i<=n; i++) {
		cin >> a[i];
		s += a[i];
	}
	clog << s << " ";
	cout << tim_vi_tri();
	return 0;
}
