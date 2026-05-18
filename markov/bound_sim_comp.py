#! /usr/bin/python
import random
import numpy as np
import pandas as pd
from numpy.linalg import matrix_power
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy.optimize import curve_fit
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('-s', '--save', action='store_true')
parser.add_argument('-n', '--noshow', action='store_true')
args = parser.parse_args()

sfs_number_file = './data/sfs.txt'
df = pd.read_csv(sfs_number_file)

data = pd.Series()
krange = range(2, 30)
nrange = list(range(min(df["N"])-500, max(df["N"])+500, 500))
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

# # the fitted curve is indistinguishable from the MC function, therefore not
# # included in the final plot
#popt, pcov = curve_fit(sinlog, function.index, function, (0.5963, 0.0026, 6.2, 21))
#print(*popt)

plt.figure(figsize=(9, 4))

plt.plot(nrange, function, label='Markov chain result')
df = df.groupby('N')['p'].mean()
print(df)
plt.scatter(df.index, df, label='Experimental values')
#plt.plot(nrange, [sinlog(n, *popt) for n in nrange], alpha=0.5)
plt.xlabel('N')
plt.ylabel('$p_N$')
#plt.legend()
if args.save:
    plt.savefig('./images/indep_comparison.pdf', dpi=200, bbox_inches='tight')
    plt.xscale('log')
    plt.savefig('./images/indep_comparison_logscale.pdf', 
            dpi=200, bbox_inches='tight')
if not args.noshow:
    plt.show()

