# -*- coding: utf-8 -*-
"""check_rules.py: every rule that the notes give in today's notation, tested against the Julian calendar.
Run: python -I -B -X utf8 check_rules.py
Year of the world A begins on 1 Maskaram. Epoch: 1 Maskaram of the year 5501 = 29 August AD 8 (Julian)."""
def jdn(y, m, d):                                   # Julian calendar -> Julian day number (weekday: jdn % 7, 0 = Monday)
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def easter(y):                                      # Julian Easter, Meeus' form; the only outside standard
    a, b, c = y % 4, y % 7, y % 19; d = (19 * c + 15) % 30; e = (2 * a + 4 * b - d + 34) % 7
    m, dd = divmod(d + e + 114, 31); return jdn(y, m, dd + 1)
E0 = jdn(8, 8, 29)
def newyear(A): return E0 + 365 * (A - 5501) + (A // 4 - 5501 // 4)          # six days of Pagwemen in A = 3 mod 4
def wd(j): return (j + 1) % 7 + 1                                           # 1 Sunday ... 7 Saturday
NAMES = ['Maskaram', 'Teqemt', 'Hedar', 'Tahsas', 'Terr', 'Yakkatit', 'Magabit', 'Miyazya', 'Genbot', 'Sane', 'Hamle', 'Nahase', 'Pagwemen']
def md(n): return (n - 1) // 30 + 1, (n - 1) % 30 + 1                        # day of the year -> month, day
def r(x, m): return x % m or m                                              # remainder, with m for 0
INC = {7: 8, 1: 7, 2: 6, 3: 5, 4: 4, 5: 3, 6: 2}                             # weekday of the matqe -> addition for Nineveh
OFF = dict(fast=14, olives=41, hosanna=62, easter=69, priests=93, ascension=108, fifty=118, apostles=119, salvation=121)
def year(A):
    w = (r(A, 19)) - 1; e = 11 * w % 30; q = r(19 * w, 30)
    s = 5 * (A // 4) + A % 4; t = r(s - 1, 7); J = r(s + 2, 7)
    mm = 1 if q >= 15 else 2; nm = 30 * (mm - 1) + q                         # the day of the matqe in the year
    wq = r(t + q + 2 * (mm - 1) + 2, 7); nn = nm + 120 + INC[wq]             # Nineveh as day of the year
    Y = dict(A=A, w=w, e=e, q=q, t=t, J=J, mm=mm, nm=nm, wq=wq, nineveh=nn, term=nm + 190)
    for k, v in OFF.items(): Y[k] = nn + v
    return Y
def night(n, e, one=0):                                                     # age of the moon by night; pairs of months counted from 1
    m, d = md(n); return r(e + d + (m + 1) // 2 + one, 30)
if __name__ == '__main__':
    lo, hi = 5501, 5501 + 3 * 532; bad = 0; rng = {}; nrng = {}
    def ck(c, *a):
        global bad
        if not c: bad += 1; print('FAIL', *a)
    for A in range(lo, hi):
        Y = year(A); ny = newyear(A); L = 366 if A % 4 == 3 else 365
        ck(newyear(A + 1) - ny == L, A, 'length'); ck(wd(ny) == Y['J'], A, 'day of John'); ck(r(Y['J'] - 3, 7) == Y['t'], A, 'tentayon')
        for n in range(1, L + 1):
            m, d = md(n); ck(wd(ny + n - 1) == r(Y['t'] + d + 2 * (m - 1) + 2, 7), A, n, 'weekday')
        ea = easter(A - 5492) - ny + 1; ck(ea == Y['easter'], A, 'easter', ea, Y['easter'])
        ck((Y['e'] + Y['q']) == 30, A, 'sum 30'); ck(wd(ny + Y['term'] - 1) == r(Y['wq'] + 1, 7), A, 'terminus weekday')
        wt = r(Y['wq'] + 1, 7); ck(Y['term'] + (8 - wt) == Y['easter'], A, 'terminus -> Easter')
        ck(md(Y['term'])[1] == r(Y['q'] + 10, 30), A, 'terminus day'); ck(Y['e'] + md(Y['term'])[1] in (10, 40), A, '10 or 40')
        ck(wd(ny + Y['nineveh'] - 1) == 2 and wd(ny + Y['fast'] - 1) == 2, A, 'Mondays')
        for k in ('nm', 'term', 'nineveh', *OFF): rng.setdefault(k, set()).add(Y[k]); nrng.setdefault(k, set()).add(night(Y[k], Y['e']))
        rng.setdefault('jews', set()).add(Y['nm'] + 9); rng.setdefault('tabernacles', set()).add(Y['nm'] + 14)
        for k, v in dict(jews=9, tabernacles=14).items(): nrng.setdefault(k, set()).add(night(Y['nm'] + v, Y['e']))
    print('years', lo, 'to', hi - 1, 'failures', bad)
    f = lambda n: f'{md(n)[1]} {NAMES[md(n)[0] - 1]}'
    for k in rng: print(k, f(min(rng[k])), '-', f(max(rng[k])), '| night count', sorted(nrng[k]))
    st = 5777                                                              # first year of Diocletian
    print('fast on 1 Yakkatit in years', [A - st + 1 for A in range(st, st + 532) if md(year(A)['fast']) == (6, 1)])
    print('Easter on 30 Miyazya in years', [A - st + 1 for A in range(st, st + 532) if md(year(A)['easter']) == (8, 30)])
    ok = [s for s in range(532) if [i + 1 for i in range(532) if md(year(5852 + s + i)['fast']) == (6, 1)] == [35, 130, 225, 320]]; print('starts mod 532 that give 35, 130, 225, 320:', [(5852 + s) % 532 for s in ok])

    print('nineteen years: epact, matqe, birth of next epact'); base = next(A for A in range(7000, 7100) if A % 19 == 1)
    for k in range(19):
        Y = year(base + k); nx = 11 * (k + 1) % 30 if k < 18 else 0; print(k + 1, Y['e'], f(Y['nm']), 'next', nx, 'born', f(365 - nx + 1) if nx else '-')
    b = next(A for A in range(7000, 8000) if A % 19 == 1 and A % 4 == 1)
    for i, n in enumerate(['Matthew', 'Mark', 'Luke', 'John']): print(n, [year(b + i + 4 * j)['e'] for j in range(19)])
    for A in (7500, 7503): Y = year(A); print(A, {k: (f(v) if k in ('nm', 'term', 'nineveh') or k in OFF else v) for k, v in Y.items()}, 'jews', f(Y['nm'] + 9), 'tab', f(Y['nm'] + 14), 'JDN newyear', newyear(A), 'Easter wd', wd(newyear(A) + Y['easter'] - 1))
