#! /usr/bin/python
import random
import numpy as np
import pandas as pd
from numpy.linalg import matrix_power
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit


data = pd.Series()
krange = range(2, 30)
nrange = list(range(2000, 3000001, 1000))
function = pd.Series()
for n in nrange:
    for k in krange:
        eps = np.longdouble(4) ** (-k)
        one = np.longdouble(1)
        nil = np.longdouble(0)
        P = np.array([
            [one-7*eps, 3*eps, 3*eps, nil, eps],
            [nil, one-4*eps, nil, 3*eps, eps],
            [nil, nil, one-4*eps, 3*eps, eps],
            [nil, nil, nil, one-eps, eps],
            [nil, nil, nil, nil, one]
        ], dtype=np.longdouble)
        Pn = matrix_power(P, n)
        data[k] = Pn[0,3]
    function[n] = sum(data)

def sinlog(x, a, b, c, d):
    return a + b*np.sin(c*np.emath.logn(4, x) + d)

popt, pcov = curve_fit(sinlog, function.index, function, (0.5963, 0.0026, 6.2, 21))
print(*popt)

plt.figure(figsize=(9, 4))
#for x in (2200, 9100, 37000, 150000, 608000, 2455000):
#    plt.axvline(x=x, color='orange')

plt.plot(nrange, function)
plt.plot(nrange, [sinlog(n, *popt) for n in nrange])
plt.xlabel('$N$')
plt.ylabel('probability')
plt.title(f'Probability of SFS starting at a random position of sample')
#plt.savefig('img/bound3.png', dpi=200)
#plt.xscale('log')
#plt.savefig('img/bound4.png', dpi=200)
plt.show()

