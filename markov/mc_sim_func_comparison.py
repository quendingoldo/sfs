#! /usr/bin/python
import random
import numpy as np
import pandas as pd
from numpy.linalg import matrix_power
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

data = pd.Series()
krange = range(2, 21)
#nrange = range(200, 12001, 200)
nrange = [*range(100, 600, 100), *range(600, 12001, 200)]
function = pd.Series()
for n in nrange:
    for k in krange:
        P = np.array([
            [1-7/4**k, 3/4**k, 3/4**k, 0, 1/4**k],
            [0, 1-4/4**k, 0, 3/4**k, 1/4**k],
            [0, 0, 1-4/4**k, 3/4**k, 1/4**k],
            [0, 0, 0, 1-1/4**k, 1/4**k],
            [0, 0, 0, 0, 1]])
        Pn = matrix_power(P, n)
        # mutation at start + k-2 mutations inside + mutation at end
        data[k] = Pn[0,3] * (k-2) + Pn[1,3] + Pn[2,3]
    function[n] = sum(data/sum(data) * krange)

def func(x, a, b):
    return a * np.emath.logn(4, x) + b
popt, pcov = curve_fit(func, function.index, function)
print('Markov:', popt)

df = pd.read_csv('../lengths/data/means.txt')
df['N'] = 2 * df['n'] # for reverse strand

popt, pcov = curve_fit(func, df['N'], df['average SFS length'])
print('Experiment:', popt)

plt.figure(figsize=(9,5))
plt.plot(nrange, function, label='Markov chain estimated length')
plt.scatter(df['N'], df['average SFS length'], label='Simulation estimated length')
plt.xlabel('N')
plt.ylabel('SFS length')
plt.legend()
plt.savefig('./images/mc_sim_comparison.pdf', bbox_inches='tight')
#plt.show()

